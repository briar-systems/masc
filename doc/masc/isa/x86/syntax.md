[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **syntax**

# masc.isa.x86.syntax

the x86 assembly syntax, intel's, with no register prefix

every row's template and the index by mnemonic are generated from XED (gen_syntax): the prefix words, the mnemonic
and the operands comma separated, in XED's order but where the overlay's operands topic states another, evex's opmask
and `{z}` in braces after the operand they decorate, and a rounding control or `{sae}` after the last operand that is
no immediate. what is written here is what the generator cannot state, the hooks of the operands the framework does
not spell from a table:
  immediates  the core's decimal expressions, a negative value as `-16`, so an immediate that decodes signed prints signed and one that decodes either way
              prints unsigned, and a register's name is never read as a symbol
  memory      `<size> ptr <segment>:[<base> + <scale>*<index> + <displacement>]{1to<n>}`, each part absent when the
              address has none, the displacement subtracted when negative and dropped when zero beside a register.
              the size is the word of the bits the operand accesses (byte, word, dword, fword, qword, tbyte, xmmword,
              ymmword, zmmword), of one element under a broadcast, none for bits no word names or for an address
              computed but never accessed, as lea's, or the word the template's hole format names, `-` for none,
              where the overlay's operand type is another than the access, as a prefetch's byte. a word the format
              names with a `!` after it must be written, as a far pointer's offset width. memory written with no
              size reads as the code width's for call, jmp, push and pop, and else as the one size the rows that
              read the text take, refused where they take more than one, so `add eax, [rax]` reads and
              `add [rax], 1` is refused. a size word on memory that states no width, `-` or an address never
              accessed, is read and ignored, as `lea rax, qword ptr [rcx]` and `lgdt fword ptr [rax]`, and one
              naming another width than a stated one is refused. rip is the base of a rip-relative address, eip of one whose operand addresses
              by 32-bit registers alone, as enqcmd's 67 row, and the segment a string operand fixes is written, as
              es of `es:[di]`. the displacement may name a symbol and its addend, as `[rip + ext + 8]`, whose fixup
              the ModRM kind chooses: pc-relative from the instruction's end for a rip-relative address, as
              R_X86_64_PC32 ext-4, else absolute
relative targets are the core's expression of their offset. registers are written by name, x87's as st(1), and read
without regard to case.

a symbol takes a relocation specifier after it, under each format, after a bare name, and without regard to case: `@PLT` on a call's or a jump's
target, and on a displacement or a 32-bit immediate the got, plt, tls and tlsdesc kinds, `@GOTPCREL`, `@GOT`,
`@GOTOFF`, `@TPOFF`, `@DTPOFF`, `@GOTTPOFF`, `@TLSGD`, `@TLSLD`, `@TLSDESC` and `@TLSCALL`, and i386's `@NTPOFF`,
`@INDNTPOFF`, `@GOTNTPOFF` and `@TLSLDM`, each bound on the architectures that relocate it
(masc.isa.x86.fixup), and on a 64-bit immediate `@GOT`, `@GOTOFF`, `@PLTOFF`, `@TPOFF` and `@DTPOFF`. a
displacement reads them whichever field holds it, a ModRM displacement or an a0 to a3 move's address, and its
address chooses the relocation (PLACEMENTS). under mach-o `@GOTPCREL` and `@TLVP` are read, and under coff
`@SECREL32` and `@IMGREL`, each its own format's (masc.isa.x86.fixup). no `@GOTPCRELX` and no `@DTPMOD` is read.

Source: [`src/isa/x86/syntax.mach`](../../../../src/isa/x86/syntax.mach)

Uses types from [`masc.core.syntax`](../../core/syntax.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SIZE` | `str` | `"memory operand states no size, or another than the instruction's"` |  |
| `NOT_SCALE` | `str` | `"the index scale is none of 1, 2, 4 and 8"` |  |
| `NO_ADDRESS` | `str` | `"memory operand is no address the syntax reads"` |  |
| `TWO_PARTS` | `str` | `"memory operand names its base, index or displacement twice"` |  |
| `NEGATED` | `str` | `"memory operand subtracts a symbol"` |  |
| `NO_BROADCAST` | `str` | `"memory operand broadcasts no element count it admits"` |  |
| `UNWORDED` | `str` | `"far pointer states no size: write word, dword or qword before it, the width of its offset"` |  |
| `SYNTAX` | `masc.core.syntax.Syntax` | `core_syntax.Syntax{...}` | intel's syntax |

