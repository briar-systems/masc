# Assembly source

This page states what the machine sets (x86, AArch64, RISC-V) share. Each
set's own page states its comments, operands and directives. The WebAssembly
and SPIR-V texts are read by readers of their own, see [wasm](wasm.md) and
[spir-v](spirv.md).

## Statements

Source is a run of statements. A statement is a label, a directive, whose
name starts with a dot, or an instruction. A line holds any number of them.
Labels come before what follows them on the line, and the set's separator,
`;` on every machine set, ends a statement within a line.

```
"odd name": MOV RAX, 1 /* block comment */ ; RET
```

That one line is a label and two instructions. Mnemonics and register names
read without regard to case on every machine set, and disassembly prints them
in lower case.

## Comments

A line comment runs from the set's marker to the end of the line:

| set     | line comment |
|---------|--------------|
| x86     | `#`          |
| AArch64 | `//`         |
| RISC-V  | `#`          |
| wasm    | `;;`         |
| SPIR-V  | `;`          |

On the machine sets a comment may also run from `/*` to `*/`, across lines. It
is blank wherever it stands, so inside a statement it ends nothing:
`mov rax, /* one */ 1` is one instruction, and a statement whose block comment
spans lines goes on after it. A comment that is not closed is refused.

## Names

A name is written bare when it is a letter, `_`, `.` or `$`, then letters,
digits, `_`, `.` and `$`. Any other name is written in double quotes, with `\`
before each `"` and `\` it holds. Those are the only two escapes a quoted name
takes.

A bare `.` is the place, the current offset. Digits then `b` or `f`, as `1b`
and `2f`, refer back or forward to the nearest numbered label `1:` or `2:`.
Written in quotes, `"."` and `"1b"` are symbols of those names.

Names that start with the dialect's private prefix are kept out of the
object's symbol table: `.L` on ELF, wasm, SPIR-V and COFF for x86-64 and
AArch64, `L` on Mach-O and on COFF for 32-bit x86. Labels the assembler and
the disassembler make with no name use the stem `.Ltmp` or `Ltmp` with a
number after it.

A `.type` or `.size` of a private name is kept, and a symbol the object keeps
for the name, as for one a relocation names into a merged section, carries it.

## Numbers, characters and strings

A number is decimal, hexadecimal after `0x`, binary after `0b`, octal after
`0o`, or octal after a leading `0`, so `010` is 8. Numbers are read up to 64
bits, as their bit pattern.

A character `'a'` is its byte. In a character `\n`, `\t`, `\r`, `\b`, `\f`
and up to three octal digits, as `'\101'`, are escapes, and a backslash
before any other byte is that byte. A string takes the same escapes and also
`\x` with hexadecimal digits, as `"\x41"`.

## Expressions

An operand or datum may be an expression of terms joined by binary operators,
with unary `-`, `+`, `~` and `!` and parentheses. A term is a number, a
character, a name, a numbered label reference or a relocation specifier.
A term nests in at most 256 unary operators and parentheses.

| precedence | operators                                    |
|------------|----------------------------------------------|
| 4, tightest | `*` `/` `%` `<<` `>>`                       |
| 3          | `\|` `&` `^` `!` (or not: `a ! b` is `a \| ~b`) |
| 2          | `+` `-` `==` `!=` `<>` `<` `>` `<=` `>=`     |
| 1          | `&&` `\|\|`                                  |

A comparison is -1 when it holds and 0 when it does not. `&&` and `||` are 1
or 0. Every operator folds constants. Only `+` and `-` take a symbol: a
symbol plus or less a constant, or the difference of two symbols, which the
layout measures.

```
    .byte 3 > 2, 3 < 2, 1 <> 2, 2 == 2
    .byte 6 ! 1, ~0, -(4), 0b1010, 0o17, 017, 'a', '\n', '\101'
    .byte 7 % 4, 1 + 2 * 3, (1 + 2) * 3, 1 << 2 + 1, 5 && 0, 0 || 3
a:  .quad 0
b:  .quad b - a + 1
```

assembles to the bytes `ff 00 ff ff`, `fe ff fc 0a 0f 0f 61 0a 41`,
`03 07 09 05 00 01`, and two quads 0 and 9.

## Labels and symbols

A label `name:` defines a symbol at the place. A symbol is local until a
directive binds it otherwise:

| directive                      | meaning                                         |
|--------------------------------|-------------------------------------------------|
| `.globl name`, `.global name`  | bind globally. both take several names          |
| `.weak name`                   | bind weakly                                     |
| `.local name`                  | bind locally (ELF)                              |
| `.unique name`                 | bind as the one definition in the process (ELF `STB_GNU_UNIQUE`) |
| `.hidden`, `.internal`, `.protected` | set the visibility                        |
| `.type name, @kind`            | the kind, as `@function`, `@object` or `@gnu_indirect_function` (ELF). `%` may stand for `@` |
| `.size name, expr`             | the size (ELF)                                  |
| `.def name`, `.scl n`, `.type n`, `.endef` | a COFF symbol's class and type      |
| `.set name, expr`, `.equ name, expr` | equate a name to a value or symbol        |
| `name = expr`                  | the same as `.set`                              |
| `.comm name, size, align`      | common storage                                  |
| `.lcomm name, size, align`     | local storage in the zeroed section `.bss` enters |
| `.weak_anti_dep name`          | a weak external searched as an anti-dependency (COFF), its fallback the name's `.set` |

The third operand of `.comm` and `.lcomm` states the alignment, and the
format says what it counts. On ELF it is the boundary in bytes, so `16` aligns
to 16 bytes. On Mach-O it is the power of two of the boundary, so `4` aligns to
16 bytes. On COFF `.comm` takes a power of two and `.lcomm` takes bytes. With
none stated the storage is aligned to the largest power of two not above its
size, at most 16 bytes. Local storage is a data object of its stated size.

COFF reads `.scl` 2 (external) and 3 (static) and `.type` 32 (function) and 0
(none). Mach-O holds no symbol kind or size, so its text states neither.

A symbol named in an operand and defined nowhere becomes an undefined global.
The one exception is the name of the section the format writes the line table
to, `.debug_line` on ELF, in a source that states `.loc` lines. It names the
start of the table those lines make, as `.long .debug_line` in a DWARF unit
names its table, unless the source declares the name itself.

## Data, fill and alignment

| directive                          | meaning                                    |
|------------------------------------|--------------------------------------------|
| the set's integer data directives  | see each set's page for names and widths   |
| `.float x`, `.double x`            | IEEE 754 binary32 and binary64 values      |
| `.ascii "s"`                       | the string's bytes                         |
| `.asciz "s"`, `.string "s"`        | the string's bytes and a zero              |
| `.uleb128 n`, `.sleb128 n`         | LEB128 values                              |
| `.zero n`, `.skip n`               | n zero bytes                               |
| `.fill count, size, value`         | count copies of value, size bytes each     |
| `.align n`                         | align, in bytes on x86 and as a power of two on AArch64 and RISC-V |
| `.balign n`                        | align to n bytes                           |
| `.p2align n`                       | align to 2^n bytes                         |
| `.fit n, label`                    | lay the code up to `label` in as few n-byte blocks as its length allows |
| `.reloc offset, KIND, expr`        | a relocation stated by hand, by the format's name of its kind, or mink's, as `secrel32` on Mach-O, whose records state no section offset |

An alignment in a code section is filled with the set's no-op patterns.

Every alignment takes an optional fill byte and an optional limit after its
boundary, the most bytes it pads. `.fit n, label` takes them after its label.
`.fit` pads to the boundary only where the code from the directive to `label`
would otherwise reach into one more n-byte block than its length needs, which
is at most its length less one, modulo n. The length is the one the settled
layout gives, after every branch has taken its final form. An alignment inside
the span counts at the size the pass before gave it. An alignment with a span
of its own inside a span is refused, naming both labels: each one's padding
would move the other, and no growth bounds that. `label` must be placed after
the directive in the same section. A code alignment the linker realigns
takes no limit and no span.

Padding never changes whether the layout settles. A pass places every fragment
from the sizes the passes before left, and only instructions and leb128 values
grow from pass to pass. Each only grows, and each has a longest form, so the
number of passes stays bounded. The padding is worked out again in each pass
from that pass's offsets and lengths. The pass that settles is the one where
nothing grows, so its padding is measured against the final encodings.

## Sections

An assembly starts in `.text` (`__TEXT,__text` on Mach-O). The directives
that enter a section by its own name, which then takes the format's
convention for that name, are:

- ELF and COFF: `.text`, `.data`, `.bss`
- Mach-O: `.text`, `.const`, `.cstring`, `.literal4`, `.literal8`,
  `.literal16`, `.data`, `.const_data`, `.static_data`, `.mod_init_func`,
  `.mod_term_func`, `.bss`, `.tdata`, `.tbss`
- every format: `.strings N` and `.constants N`, a section of merged
  strings of N-byte units or of merged N-byte constants, under the name the
  format gives that kind, as `__TEXT,__cstring` or `__TEXT,__literal8` on
  Mach-O. COFF, which has no merged section, holds each literal in a
  select-any comdat named by the MSVC literal name. Each statement opens a
  section of its own, except on Mach-O, which cuts one at its symbols

`.pushsection` and `.popsection` keep a stack of sections, and `.previous`
returns to the section before the current one.

`.section` takes the format's grammar after the section's name:

- ELF: `"flags", @type, entsize, linked, signature, comdat, unique, number`.
  A section with no stated flags takes ELF's convention for its name. A `G`
  flag with a signature and `comdat` puts the section in a comdat group, and
  an `o` flag with the name of a section orders it after that one. `unique,
  N` opens a section apart from the others of its name. A group that is no
  comdat group is refused. The types are `progbits`, `nobits`, `note`,
  `init_array`, `fini_array` and `preinit_array`, and `0x6ffffff4` for the
  stack trace records of SHT_GNU_SFRAME.
- Mach-O: the name as `segment,section`, then `type, attribute+attribute`.
  The types are the S_ section types spelled in lower case, as `regular`,
  `zerofill` or `cstring_literals`, and the attributes read are
  `pure_instructions` and `debug`, `no_dead_strip` for a section a linker
  keeps when nothing reaches it, and `live_support` for one it keeps piece by
  piece while what each piece refers to is kept.
- COFF: `"flags", selection, symbol, unique, number`. The flag letters are
  `x` code, `d` initialized data, `b` uninitialized data, `i` link information, `w`
  writable, `r` read only, `D` dropped by the link and `n` removed by the
  link, a section no image loads. The selections are
  `discard`, `one_only`, `same_size`, `same_contents`, `largest` and
  `associative`. A link drops a section under a selection that nothing
  reaches, and always keeps one with none, `.text` among them. A selection
  with no symbol, as `.section .pdata$f, "dr", discard`, is led by the
  section's own symbol, as mingw compilers write `.pdata$name` and
  `.xdata$name`. Only an unwind section, under any selection but
  `associative`, or a section under `one_only` may leave the symbol out, and
  no symbol of the object may be placed in such a section, only labels the
  symbol table leaves out, as `.Lname`. `unique, N` opens a section apart from
  the others of its name, after the selection when there is one.

```
    .section .rodata, "a", @progbits
    .section .text.hot, "ax", @progbits, unique, 1
    .section .rdata, "dr"
    .cstring
```

masc's text for a Mach-O object is its own. It shares clang's names where the
two state the same thing, and does not read all of clang's directives.

`.subsections_via_symbols` states Mach-O's flag of the same name for the
whole file.

`.alt_entry name` states a Mach-O symbol that names a further entry into the
code or data before it. A linker cuts such a file at its symbols and drops,
moves and folds each piece alone. An alternate entry starts no piece, so it
stays with the one it lies in. The directive comes before the label or the
assignment that defines the name:

```
_a:
    mov w0, #1
    .alt_entry _b
_b:
    add w0, w0, #41
    ret
    .alt_entry _c
_c = _a + 4
```

A symbol assigned an offset from another, as `_c` is, or a place inside a piece
is an alternate entry without the directive too. A private label may be named
and is one already.

`.no_dead_strip name, ...` states Mach-O symbols a linker keeps when nothing
reaches them, with the piece each lies in. A name the object does not define is
an undefined symbol of it.

`.weak_def_can_be_hidden name` states a weak Mach-O definition whose address
nothing compares, so a linker may leave it out of what the image exports. The
name needs a `.globl` and a definition.

`.variant_pcs name` on AArch64 and `.variant_cc name` on RISC-V mark an ELF
function that passes or keeps registers the architecture's base calling
convention does not. The dynamic loader then binds calls to it as it loads,
since its resolver, run on a first call, keeps only the base convention's
registers. A name the object does not define is an undefined symbol of it, and a
private label is not marked.

`.build_version macos, major, minor[, update]` states the oldest macOS a Mach-O
object runs on, and `sdk_version major, minor[, update]` after it on the same
line the SDK it was built with. `.macosx_version_min major, minor[, update]`
states the same by the command older linkers read. The last of either in a
source counts. macOS is the one Apple platform masc builds for, so it refuses the
name of another:

```
    .build_version macos, 12, 0 sdk_version 13, 1
```

`.copy name, identity` continues the current section as the copy of the
merged definition `name` of that 64-bit identity, which a link keeps one of
per name and identity. ELF and COFF hold it as a section of the current
one's kind in the group the copy's signature, `name%identity` in sixteen hex
digits, signs. Mach-O holds it as an atom of the current section, which
becomes a coalesced one, started by the next label placed, whose symbol
is a weak definition. The identity is carried in the object either way.

```
    .section __TEXT,__textcoal_nt, coalesced, pure_instructions
    .copy vector.init$u8, 0x6106117800006fdc
vector.init$u8:
```

`.object "name"` names the object, over the name the assembler gives it
from its output path. A COFF weak definition moves to a default named after
the object, `.weak.<symbol>.default.<name>`, so a listing states the name its
compiler gave. A section whose `.section` names a weak symbol as its
leader is led by that default, which holds the definition.

`.ct_begin` and `.ct_end` mark the statements between them, in one
section, as code built to run in constant time. The object carries the
ranges in mink's note, which a link and the constant-time walk read.

`.data_region [kind]` and `.end_data_region` mark the statements between them,
in one section, as data among code, which a Mach-O object lists by place and
length so a disassembler does not read them as instructions. The kind is `jt8`,
`jt16` or `jt32` for a jump table of entries that wide, or none for other data.
A region holds at most 65535 bytes, and one that holds none is left out:

```
    .data_region jt32
Ltable:
    .long Lone-Ltable, Ltwo-Ltable
    .end_data_region
```

`.loh kind label, label[, label]` states that the AArch64 instructions at two or
three labels of a Mach-O object work together to reach one address, as a linker
optimization hint. A linker that finds the address close enough then writes them
shorter. The kinds are `AdrpAdrp`, `AdrpLdr`, `AdrpAdd` and `AdrpLdrGot` of two
instructions, and `AdrpAddLdr`, `AdrpLdrGotLdr`, `AdrpAddStr` and
`AdrpLdrGotStr` of three. masc states the hint as written and does not check
that the instructions match its kind:

```
Lpage:
    adrp x0, _a@PAGE
Lload:
    ldr x0, [x0, _a@PAGEOFF]
    .loh AdrpLdr Lpage, Lload
```

`.addrsig name, ...` states that the object lists which symbols' addresses
are significant and adds the names to that list. A bare `.addrsig` states
the list with no name added. An object that states no list leaves a linker
to read significance from its relocations. A linker folding identical code
never folds two symbols whose addresses are significant, so code that
compares their addresses stays correct. ELF and COFF hold the list in
`.llvm_addrsig` and Mach-O in `__DATA,__llvm_addrsig`.

## Call frames, unwind codes and lines

The assembler reads `.cfi_*` call frame directives into the object's frame
records, which the format writes, as ELF's `.eh_frame`: `.cfi_startproc`,
`.cfi_endproc`, `.cfi_def_cfa`, `.cfi_def_cfa_offset`,
`.cfi_def_cfa_register`, `.cfi_adjust_cfa_offset`, `.cfi_offset`,
`.cfi_rel_offset`, `.cfi_val_offset`, `.cfi_register`, `.cfi_restore`,
`.cfi_undefined`, `.cfi_same_value`, `.cfi_remember_state`,
`.cfi_restore_state`, `.cfi_return_column`, `.cfi_signal_frame`,
`.cfi_escape`, `.cfi_personality`, `.cfi_lsda` and `.cfi_sections`.
`.cfi_negate_ra_state` flips whether the return address is signed, which only
AArch64's frames state, and any other architecture refuses it.

```
framed:
    .cfi_startproc
    push rbp
    .cfi_def_cfa_offset 16
    .cfi_offset rbp, -16
    mov rbp, rsp
    .cfi_def_cfa_register rbp
    pop rbp
    .cfi_def_cfa rsp, 8
    ret
    .cfi_endproc
```

On linux-x86_64 that object holds an `.eh_frame` section with its relocation.

Windows unwind codes are the `.seh_*` directives: `.seh_proc`,
`.seh_endproc`, `.seh_endprologue`, `.seh_startepilogue`, `.seh_endepilogue`,
`.seh_handler`, `.seh_pushreg`, `.seh_setframe`, `.seh_stackalloc`,
`.seh_savereg`, `.seh_savexmm`, `.seh_pushframe`, and on AArch64 the codes
listed on [its page](aarch64.md#windows-unwind-codes), from `.seh_save_reg` to
`.seh_nop`. `.seh_proc` names the label placed where the procedure starts, so
it follows that label:

```
f:
    .seh_proc f
    push rbp
    .seh_pushreg rbp
    sub rsp, 32
    .seh_stackalloc 32
    .seh_endprologue
    add rsp, 32
    pop rbp
    ret
    .seh_endproc
```

On windows-x86_64 that object holds `.xdata` and `.pdata` sections the format
writes from the frame.

`.file` and `.loc` state line records. A file of the table is numbered from
0, each directly after the last, as `.file 0 "/src" "p.c"`, and `.loc 0 3 0`
attaches line 3 of it to the next instruction or data, past any alignment
between. `.file "name"` with no number names the source file the object is of.

## Relocations

A symbol in an operand becomes a relocation, its kind chosen by the operand
and the target: a call's target on x86-64 ELF is `R_X86_64_PLT32`, a
rip-relative address `R_X86_64_PC32`, a `.quad` naming a symbol
`R_X86_64_64`. A relocation specifier after or around the symbol chooses
another kind. The specifiers are each set's, listed on its page:

- x86: `sym@PLT`, `sym@GOTPCREL`, `sym@TPOFF` and the rest
- AArch64: `:lo12:sym`, `:got:sym` and the rest, and `sym@PAGE` and the rest
  on Mach-O
- RISC-V: `%hi(sym)`, `%lo(sym)`, `%pcrel_hi(sym)` and the rest

A specifier is read only under the formats whose dialect reads it.
An `@` specifier follows the name, outside any quotes and before the addend,
as in `"a@b"@PAGEOFF+8`. The `@` inside the quotes is part of the name.

## A whole example

```
# x86-64: sections, data, relocations, numbered labels, expressions
    .text
    .globl count
    .type count, @function
count:
    xor eax, eax
1:
    cmp byte ptr [rdi], 0
    je 2f
    inc rdi; inc eax
    jmp 1b
2:
    call helper@PLT
    mov rcx, qword ptr [rip + table + 8]
    lea rdx, [rip + message]
    mov rsi, qword ptr [rip + extern_var@GOTPCREL]
    ret
    .size count, . - count

    .section .rodata, "a", @progbits
    .p2align 3
table:
    .quad count, helper
    .long 1 + 2 * 3, (1 << 4) | 0x0f, 'A', 010
message:
    .asciz "hi\n"
    .equ LIMIT, 64 - 8
    .byte LIMIT, LIMIT / 7, -1

    .data
    .weak helper
counter:
    .quad 0
    .bss
    .zero 16
    .comm shared, 32, 8
```

```
$ masc assemble b.s -t linux-x86_64 -o b.o
assembled b.s
  target       linux-x86_64
  sections     4
  symbols      8
  relocations  6
  time         1.7ms
  output       b.o
```

The text section holds `R_X86_64_PLT32` against `helper`, `R_X86_64_PC32`
against `table` and `message`, and `R_X86_64_REX_GOTPCRELX` against
`extern_var`. The `.rodata` section holds two `R_X86_64_64`.
