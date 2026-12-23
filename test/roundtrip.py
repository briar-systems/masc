#!/usr/bin/env python3
"""Round trip every object of a build through masc and compare what comes back.

usage: roundtrip.py <masc> <objects> <target> [-j <jobs>] [-k <text>]

Each object under <objects> is disassembled, its source assembled again, and the
new object's sections, relocations and global symbols compared with the first's.
The line tables and call frame tables are left out, as the text states their
records and not their bytes, and so are the names and order of local symbols: a
relocation is compared by the place it reaches. A refusal fails the run unless
KNOWN lists it for the target.
"""

import argparse
import collections
import concurrent.futures
import os
import pathlib
import struct
import subprocess
import sys
import tempfile

# what masc is known to refuse, per system and step, each removed by the change that fixes it
KNOWN = {
    ('windows', 'disassemble'): 'two sections of one name, which the dialect keeps no two of apart',  # masc#817
    ('darwin', 'assemble'): "the object's format names no kind of this relocation for the architecture",  # masc#817
}


def cstring(b, at):
    return b[at:b.index(0, at)].decode()


# the numbers a run of LEB128s holds
def lebs(b):
    numbers, n, shift = [], 0, 0
    for c in b:
        n |= (c & 127) << shift
        shift += 7
        if c < 128:
            numbers.append(n)
            n, shift = 0, 0
    return numbers


class Object:
    """The facts of an object that a round trip keeps, one of each per format.

    sections:    per (name, how many of that name came before it), its attributes, bytes and relocations
    symbols:     the symbols other objects see, sorted
    groups:      the comdat groups an ELF object states, each its signature, flags and sections
    significant: what no link may fold, the sections and the undefined names whose symbols are listed as address
                 significant. a listed local symbol whose address no relocation takes is left out, as the text
                 states it and the assembler makes no symbol for it
    """

    def __init__(self):
        self.sections = {}
        self.symbols = []
        self.groups = []
        self.significant = []
        self.taken = set()
        self.keys = {}
        self.seen = collections.Counter()

    # section `index` of the file named `name`, kept unless the text restates what it holds
    def section(self, index, name, restated, **facts):
        key = (name, self.seen[name])
        self.seen[name] += 1
        self.keys[index] = key
        if restated:
            self.keys[index] = (name, 0)
            return
        self.sections[key] = {**facts, 'relocations': []}

    # a relocation of section `index` naming symbol `symbol`, kept when the section is
    def relocation(self, index, symbol, *facts):
        self.taken.add(symbol)
        kept = self.sections.get(self.keys.get(index))
        if kept is not None:
            kept['relocations'].append(facts)

    def done(self):
        for s in self.sections.values():
            s['relocations'].sort(key=repr)
        self.significant = list(set(self.significant))
        for facts in (self.symbols, self.groups, self.significant):
            facts.sort(key=repr)
        return self


def elf(b):
    NULL, SYMTAB, STRTAB, RELA, NOBITS, GROUP, ADDRSIG = 0, 2, 3, 4, 8, 17, 0x6FFF4C03
    RISCV, PCREL_LO = 243, (24, 25)
    o = Object()
    machine, = struct.unpack_from('<H', b, 18)
    at, = struct.unpack_from('<Q', b, 40)
    count, names = struct.unpack_from('<HH', b, 60)
    heads = [struct.unpack_from('<IIQQQQIIQQ', b, at + 64 * i) for i in range(count)]
    symbols, listed = [], []
    for i, (name, kind, flags, _, offset, size, link, _, align, entry) in enumerate(heads):
        name = cstring(b, heads[names][4] + name)
        if kind == SYMTAB:
            symbols = [struct.unpack_from('<IBBHQQ', b, offset + 24 * k) for k in range(size // 24)]
            strings = heads[link][4]
        if kind in (NULL, SYMTAB, STRTAB, RELA, GROUP, ADDRSIG):
            continue
        restated = name in ('.debug_line', '.debug_line_str', '.eh_frame', '.debug_frame')
        held = b'' if kind == NOBITS else b[offset:offset + size]
        o.section(i, name, restated, kind=kind, flags=flags, align=align, entry=entry, size=size, bytes=held)

    # where symbol `s` is: its section and offset, or its name when no section holds it
    def place(s, addend):
        name, _, _, section, value, _ = s
        if 0 < section < 0xFF00:
            return o.keys.get(section), value + addend
        return cstring(b, strings + name), section, addend

    for _, kind, _, _, offset, size, _, info, _, _ in heads:
        if kind == GROUP:
            flags, *members = struct.unpack_from(f'<{size // 4}I', b, offset)
            o.groups.append((place(symbols[info], 0), flags, [o.keys[m] for m in members if m in o.keys]))
        if kind == ADDRSIG:
            listed = lebs(b[offset:offset + size])
        if kind == RELA:
            for k in range(size // 24):
                where, what, addend = struct.unpack_from('<QQq', b, offset + 24 * k)
                symbol, type_ = what >> 32, what & 0xFFFFFFFF
                # a riscv low half names the instruction of its high half, and takes the address that one names
                taken = None if machine == RISCV and type_ in PCREL_LO else symbol
                o.relocation(info, taken, where, type_, place(symbols[symbol], addend))
    o.significant = [place(symbols[k], 0)[0] for k in listed if k in o.taken or symbols[k][1] >> 4]
    for s in symbols:
        if s[1] >> 4:
            o.symbols.append((cstring(b, strings + s[0]), s[1], s[2], place(s, 0), s[5]))
    return o.done()


def coff(b):
    EXTERNAL, WEAK, UNINITIALIZED = 2, 105, 0x80
    o = Object()
    _, count, _, table, symbols, optional, _ = struct.unpack_from('<HHIIIHH', b, 0)
    strings = table + 18 * symbols

    def text(raw):
        zero, at = struct.unpack('<II', raw)
        return cstring(b, strings + at) if zero == 0 else raw.rstrip(b'\0').decode()

    # each symbol by its index, and per section the selection and the owner its definition states
    syms, comdats = {}, {}
    k = 0
    while k < symbols:
        raw, value, section, kind, storage, more = struct.unpack_from('<8sIhHBB', b, table + 18 * k)
        syms[k] = (text(raw), value, section, kind, storage)
        if storage == 3 and value == 0 and more and section > 0 and section not in comdats:
            _, _, _, _, owner, rule = struct.unpack_from('<IHHIHB', b, table + 18 * (k + 1))
            comdats[section] = (rule, owner)
        k += 1 + more

    heads = [struct.unpack_from('<8sIIIIIIHHI', b, 20 + optional + 40 * i) for i in range(count)]
    names, listed = [], []
    for i, (raw, _, _, size, at, _, _, _, _, flags) in enumerate(heads):
        name = raw.rstrip(b'\0').decode()
        names.append(cstring(b, strings + int(name[1:])) if name.startswith('/') else name)
        held = b'' if flags & UNINITIALIZED else b[at:at + size]
        if names[i] == '.llvm_addrsig':
            listed = lebs(held)
            continue
        rule, owner = comdats.get(i + 1, (0, 0))
        o.section(i + 1, names[i], names[i] == '.debug$S', flags=flags, size=size, bytes=held, rule=rule, owner=owner if rule == 5 else 0)

    def place(s):
        name, value, section, _, _ = s
        return (o.keys[section], value) if section > 0 else (name, section, value)

    for i, (_, _, _, _, _, at, _, relocs, _, flags) in enumerate(heads):
        first = 0
        if flags & 0x01000000 and relocs == 0xFFFF:
            relocs, first = struct.unpack_from('<I', b, at)[0], 1
        for k in range(first, relocs):
            where, sym, kind = struct.unpack_from('<IIH', b, at + 10 * k)
            o.relocation(i + 1, sym, where, kind, place(syms[sym]))
    o.significant = [place(syms[k])[0] for k in listed if k in o.taken or syms[k][4] in (EXTERNAL, WEAK)]
    for s in syms.values():
        if s[4] in (EXTERNAL, WEAK):
            o.symbols.append((s[0], s[3], s[4], place(s)))
    return o.done()


def macho(b):
    SEGMENT, SYMTAB, ZEROFILL = 0x19, 2, (1, 12, 18)
    o = Object()
    commands, = struct.unpack_from('<I', b, 16)
    at, heads, symbols, strings = 32, [], [], 0
    for _ in range(commands):
        command, size = struct.unpack_from('<II', b, at)
        if command == SEGMENT:
            count, = struct.unpack_from('<I', b, at + 64)
            heads += [struct.unpack_from('<16s16sQQIIIIIII', b, at + 72 + 80 * i) for i in range(count)]
        if command == SYMTAB:
            table, count, strings, _ = struct.unpack_from('<IIII', b, at + 8)
            symbols = [struct.unpack_from('<IBBHQ', b, table + 16 * k) for k in range(count)]
        at += size
    for i, (name, segment, _, size, offset, align, _, _, flags, *_) in enumerate(heads):
        name = ','.join(n.rstrip(b'\0').decode() for n in (segment, name))
        restated = name in ('__DWARF,__debug_line', '__DWARF,__debug_line_str', '__TEXT,__eh_frame', '__LD,__compact_unwind')
        held = b'' if flags & 0xFF in ZEROFILL else b[offset:offset + size]
        o.section(i + 1, name, restated, flags=flags, align=align, size=size, bytes=held)

    def place(s):
        name, kind, section, _, value = s
        name = cstring(b, strings + name)
        # a local place is its section and offset, and a symbol other objects see is its name, which its atom moves by
        return (o.keys[section], value - heads[section - 1][2]) if section and not kind & 1 else (name, kind, value)

    for i, (_, _, _, _, _, _, relocs, count, *_) in enumerate(heads):
        for k in range(count):
            where, info = struct.unpack_from('<iI', b, relocs + 8 * k)
            to = place(symbols[info & 0xFFFFFF]) if info >> 27 & 1 else info & 0xFFFFFF
            o.relocation(i + 1, info & 0xFFFFFF, where, info >> 24, to)
    for s in symbols:
        if s[1] & 1 and not s[1] & 0xE0:
            o.symbols.append((s[3], place(s), o.keys.get(s[2])))
    return o.done()


def read(path):
    b = pathlib.Path(path).read_bytes()
    if b[:4] == b'\x7fELF':
        return elf(b)
    if b[:4] == b'\xcf\xfa\xed\xfe':
        return macho(b)
    return coff(b)


# a few words on how two values of one fact differ
def shown(x, y):
    if isinstance(x, bytes):
        at = [i for i, (p, q) in enumerate(zip(x, y)) if p != q][:4]
        return f'differ at {", ".join(map(hex, at))}' if at else 'differ in length'
    if isinstance(x, list):
        return f'{[r for r in x if r not in y][:2]} became {[r for r in y if r not in x][:2]}'
    return f'{x} became {y}'


# how object `y` differs from `x`, a line each
def differences(x, y):
    found = []
    for key in sorted(x.sections.keys() | y.sections.keys()):
        name = key[0] if key[1] == 0 else f'{key[0]} ({key[1] + 1})'
        if key not in y.sections:
            found.append(f'{name} is lost')
        elif key not in x.sections:
            found.append(f'{name} is new')
        else:
            for fact, was in x.sections[key].items():
                now = y.sections[key][fact]
                if was != now:
                    found.append(f'{name} {fact}: {shown(was, now)}')
    for fact in ('symbols', 'groups', 'significant'):
        was, now = getattr(x, fact), getattr(y, fact)
        if was != now:
            found.append(f'{fact}: {shown(was, now)}')
    return found


# object `path` round tripped: the refusal it met as its step and message, and what differs
def trip(masc, path, target):
    with tempfile.TemporaryDirectory() as made:
        source, again = os.path.join(made, 'a.s'), os.path.join(made, 'a.o')
        for step, line in (('disassemble', [path, '-o', source]), ('assemble', [source, '-o', again])):
            run = subprocess.run([masc, step, '-q', '-t', target, *line], capture_output=True, text=True, timeout=600)
            if run.returncode:
                return (step, (run.stderr or run.stdout).strip()), []
        return None, differences(read(path), read(again))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('masc')
    p.add_argument('objects')
    p.add_argument('target')
    p.add_argument('-j', type=int, default=os.cpu_count())
    p.add_argument('-k', default='', help='only the objects whose path holds this')
    a = p.parse_args()

    paths = sorted(str(f) for f in pathlib.Path(a.objects).rglob('*.o') if a.k in str(f))
    known = {step: text for (sys_, step), text in KNOWN.items() if a.target.startswith(sys_ + '-')}
    met, failed = 0, 0
    with concurrent.futures.ThreadPoolExecutor(a.j) as pool:
        for path, (refusal, found) in zip(paths, pool.map(lambda f: trip(a.masc, f, a.target), paths)):
            if refusal and refusal[0] in known and known[refusal[0]] in refusal[1]:
                met += 1
                continue
            if refusal or found:
                failed += 1
                print(f'{path}: {refusal[0] + " refused: " + refusal[1] if refusal else "; ".join(found)}')

    print(f'{a.target}: {len(paths)} objects, {failed} failed, {met} refused as known')
    if not paths:
        sys.exit('no objects')
    sys.exit(1 if failed else 0)


main()
