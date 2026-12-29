# Disassembly and listings

masc prints source from two places. `disassemble` reads an object file's
bytes. `listing` reads what the builder was asked for while it assembled a
source. Both print text that `assemble` reads back.

## disassemble

`disassemble` reads the object through mink's registered formats, its format
sniffed from its magic, so any format mink converts to its neutral object
disassembles alike, but for [a relocatable wasm object](#modules). It prints,
in order:

1. the symbols' bindings, visibilities, kinds and sizes, and the equated
   names, before any section
2. each section under the directive that enters it, with its symbols as
   labels at their offsets
3. each code section decoded and printed in the set's syntax
4. every other section, and any bytes of a code section that decode as no
   instruction, as data directives

A relocation prints as the symbol of the operand it patches, under the
specifier the syntax spells its kind by, or as a datum, as `.quad sym`. A
relocation no statement takes is stated by a `.reloc` after the statement it
patches, by the format's name of its kind:

```
	.section .pdata, "dr", associative, .text
	.balign 4
	.reloc 0, IMAGE_REL_AMD64_ADDR32NB, .Ltmp0
	.byte 0x00, 0x00, 0x00, 0x00
```

A place a relocation names that has no symbol of its own, as a section
symbol, gets a label of the dialect's temporary stem, `.Ltmp0` and on. A
place inside an instruction is named by the label at the instruction's start
and an addend, as `.Ltmp0+4`. So does a place a Mach-O record names by its
section, even where a symbol lies there, so the record written again names the
section too.

### The round trip

A statement is printed only when it reads back to the same bytes: its text
is parsed again as the assembler parses it, given the shortest form the
assembler would give it, and encoded, and the bytes and relocations must be
the ones the object holds. A statement that does not read back is printed as
data, never as a guessed instruction.

```
$ masc assemble b.s -t linux-x86_64 -o b.o -q
$ masc disassemble b.o -t linux-x86_64 -o b2.s -q
$ masc assemble b2.s -t linux-x86_64 -o b2.o -q
```

`b.o` and `b2.o` hold the same section bytes and the same relocations. The
order of the symbols in the symbol table may differ, and line tables and call
frame tables, which the text states by their records, may encode the same
records otherwise.

The code is decoded under the target's selection and state, which the flags
give, not under what the source said. A source that widened its selection
with a directive needs the same selection to disassemble as instructions:

```
    .isa x86-64-v3
    .globl sum8
sum8:
    vaddps ymm0, ymm0, ymm1
    ret
```

```
$ masc disassemble avxd.o -t linux-x86_64
	.globl sum8
	.section .text, "ax", @progbits
sum8:
	.byte 0xc5
	cld
	pop rax
	.byte 0xc1
	ret
$ masc disassemble avxd.o -t linux-x86_64 --isa x86-64-v3
	.globl sum8
	.section .text, "ax", @progbits
sum8:
	vaddps ymm0, ymm0, ymm1
	ret
```

Both texts assemble back to the same bytes. The first reads the vex prefix
under a selection without avx, where no row decodes it.

Where the object's mapping symbols name the selection the code was written
under, as RISC-V's do, the disassembler reads the code under it and restates
it with the dialect's directive, as `.option arch, rv32i2p1_..._zbb1p0` (see
[RISC-V](riscv.md)). A statement that reads back only under a narrower scope
is written after the directives that move to it, as RISC-V's `.option push`,
`.option norvc` and `.option pop`.

Neither is AArch64's streaming mode. It follows the `smstart` and `smstop`
the text holds, and code that reads back only in the other mode, as a
function entered in streaming mode, is written after `.streaming`.

The x86 code width is not in the object, so code assembled after `.code32`
inside an x86_64 object decodes at 64 bits, and the byte `40` of a 32-bit
`inc eax` prints as the `{rex}` marker of the instruction after it. The
bytes still read back the same.

### What the text does not state

The traits an object states that the caller gives the assembler, as the
selection or the SPIR-V version, are noted on stderr so none is left out
silently:

```
note[disasm.unwritten] the text does not state trait riscv-arch rv64i2p1_m2p0_a2p1_f2p2_d2p2_c2p0_zicsr2p0_zifencei2p0_zmmul1p0_zaamo1p0_zalrsc1p0_zca1p0_zcd1p0, which the selection --isa names gives the assembler again (a.o)
```

A link directive the object carries, as COFF's `.drectve` or ELF's `.deplibs`
states a library to link or a symbol to export, is noted alike, a line each.
Only a warning has a spelling.

What a COFF object records that the text has no form for is noted too, a line
for each kind with how many there are: the file's timestamp and
characteristics, a section's characteristics its flags do not give, what its
definition states apart from the bytes, a symbol's storage class and type, and
the function definition record GNU as writes. The record is noted and never
written, as assemblers disagree on which functions have one and no link reads
it. So are the mapping symbols of an AArch64 object, the `$x` GNU as puts where
code starts: the disassembler reads the section by them and never prints them as
labels, and masc writes none into a COFF object, where nothing needs them:

```
note[disasm.unwritten] the text does not state 6 function definition records (a.o)
```

What an ELF or Mach-O object records past its text is noted the same way. On ELF
that is the header fields a plain header does not hold, as the OS ABI of an
object with an indirect function, a GNU property or build attribute no trait
holds, a section's type and flags its kind does not give, and the `st_other`
bits past the visibility and the variant calling convention. On Mach-O it is the
header flags, a section's reserved words and its attributes past those
`.section` reads, a symbol's `n_desc` bits and the build tools:

```
note[disasm.unwritten] the text does not state 1 build tool record (a.o)
```

`-q` drops these notes. What the text cannot state at all is refused with
`disasm.refused`, naming the section and offset, with nothing printed: a
group that is no comdat group or whose signature is empty, a link-order
owner no name reads back to, note records, index entries, a version record,
a relocation that subtracts a symbol, a call frame record no `.cfi_*` line
states and a significant address of a section symbol or a nameless one.

A copy of a merged definition whose identity the object holds by its symbol
rather than by a section's group, as on Mach-O, is stated by `.copy name,
identity` before its label. The macOS and SDK versions of a Mach-O object print
as the `.build_version` or `.macosx_version_min` line that states them. An
object that lists the symbols whose addresses are significant restates the list
by `.addrsig` lines, a Mach-O alternate entry, a symbol a link keeps
unreferenced and a weak definition it may hide print their `.alt_entry`,
`.no_dead_strip` and `.weak_def_can_be_hidden`, an ELF function of a variant
calling convention prints its `.variant_pcs` or `.variant_cc`, and the
constant-time ranges its mink note carries print as `.ct_begin` and `.ct_end`
lines. The data in code entries of a Mach-O object print as `.data_region` and
`.end_data_region` lines, and what they hold prints as data. One that overlaps
another, holds no bytes or is of a kind `.data_region` has no word for is left
to the note. Its linker optimization hints print as `.loh` lines after the
sections, but for one of a kind `.loh` has no word for or that names a place
outside a section's bytes, which the note counts.

A warning an ELF object hands the link prints as the `.gnu.warning` section
that states it, after the other sections.

Line records are restated as `.file` and `.loc` lines, a `.loc` before the
instruction or data its row starts at, and a relocation of the table they make
names it by its section, as `.long .debug_line`. Call
frame records are restated as `.cfi_*` lines: `.cfi_startproc` right after
the label of the function where its frame begins, its `.cfi_personality`,
`.cfi_lsda` and `.cfi_signal_frame`, each rule as its directive before the
statement it takes effect at, and `.cfi_endproc` where the frame ends. The
tables the object names are restated by `.cfi_sections`. A frame whose
function has a section symbol's or a nameless symbol's place is named by a
label the disassembler states there, as a relocation is. The text states
each frame's rules, not the bytes of its table: the alignment factors a
compiler encoded them in, as LLVM's data factor of -8 on riscv64, are not
restated, and the reassembled table states the same rules in the set's own.
Refused are a frame whose starting rules are not the ones the set begins
every `.cfi_startproc` from, a rule the set's factors do not divide, a rule
no directive states (an offset that scales, a save narrower than the
register's natural width, a prologue or epilogue mark), frames that overlap,
a pointer no label names, and frames on a format whose unwind table is no
call frame table. Windows unwind data prints as the `.xdata` and `.pdata`
sections' bytes and their `.reloc` lines.

A later section of a name already entered is opened apart by a unique number,
as `.section .text.hot, "ax", @progbits, unique, 1` on ELF and
`.section .rdata, "dr", unique, 1` on COFF. On COFF a section the link drops
unless something reaches it names its leader instead, as
`.section .text, "xr", one_only, name`, whether or not another has its name,
and a plain section is one the link always keeps. A COFF section whose own
symbol leads its selection, as mingw compilers write `.pdata$name` and
`.xdata$name`, prints the selection and no symbol, as
`.section .pdata$f, "dr", discard`. Mach-O has no such number,
and a later section of a name is refused.

### Aliases

Instructions print by their preferred alias unless `--no-aliases` is given:

```
$ masc disassemble a.o -t linux-aarch64 --no-aliases
...
sum:
	movz x2, #0, lsl #0
...
	orr x0, xzr, x2, lsl #0
```

### Modules

A format whose text states one module, as wasm and SPIR-V, has the object
written as that module. A SPIR-V module prints as the statements of its one
instruction stream, and a wasm module as its fields. Either is held to the
bytes the format writes, so the printed text assembles to a file of the same
bytes.

A relocatable wasm object, one with a linking section as a compiler writes
before the link, is refused. The WebAssembly text format states a module and has
no syntax for the symbols and relocations such an object holds beside it:

```
$ masc disassemble h.o -t wasi-wasm32
error[disasm.refused] relocatable wasm object, whose symbols and relocations the WebAssembly text format has no syntax for
```

## listing

`listing` assembles the source and prints the builder's record of what it
was asked for: each section's statements as written, instructions by the row
they were written in, symbols as symbols, data, fills, alignments and
differences of labels. It writes no object. Every encoding choice the
builder made is pinned in the text, and a statement written under another
view than the object's is written under the directives that make it.

```
$ masc listing d.s -t linux-x86_64
	.globl "odd name"
	.section .text, "ax", @progbits
"odd name":
	mov rax, 1
	ret
.Lhidden:
	.balign 16
	.code32
	inc eax
	.code64
	jmp .Lhidden
```

The same object disassembled:

```
$ masc disassemble d.o -t linux-x86_64
	.globl "odd name"
	.section .text, "ax", @progbits
	.balign 16
"odd name":
	mov rax, 1
	ret
.Ltmp0:
	{disp32} nop dword ptr [rax + rax]
	{rex} jmp .Ltmp0
```

The listing keeps what only the source knew: the alignment as an alignment,
the `.code32` width and the private label's name.
Disassembly keeps only what the bytes and the object hold. A listing also
writes a symbol's size as a difference of labels, as `.size add, .Ltmp0 -
add`, and a symbol's local binding, as `.local f`.

On RISC-V a listing shows the compressed form the builder chose, as
`c.add a0, a1`, where disassembly prints the preferred alias, `add a0, a0,
a1`.

A wasm source is refused with `listing.module`, as its text states its
module whole.
