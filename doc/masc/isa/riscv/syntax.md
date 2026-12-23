[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **syntax**

# masc.isa.riscv.syntax

the risc-v assembly syntax, the vendor dialect

every row's template, the respelling aliases and the index by mnemonic are
generated from riscv-opcodes and the reviewed dialect (gen_syntax). what is
written here is what the generator cannot state: the specifiers that give a
symbol its fixup kind, and the hooks for the operands the framework does not
spell from a table, immediates, which also read a vector type as its fields,
c.lui's immediate as the bits lui loads and an `.insn` opcode by its name,
literals, the `.insn` raw encodings past 64 bits as numbers of any width, and csrs, which are names of the
csr id space. the pseudo instructions of several instructions, call, tail,
lla and la, which riscv-opcodes does not hold, are the overlay's sequences
topic, generated as gen_sequence. `li` of a constant is a macro, which pseudo expands.

registers are written by their abi names and read by those or their x, f
and v names. mnemonics, names and specifiers read without regard to case.

Source: [`src/isa/riscv/syntax.mach`](../../../../src/isa/riscv/syntax.mach)

Uses types from [`masc.core.syntax`](../../core/syntax.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOT_LUI` | `str` | `"not the twenty bits lui loads"` |  |
| `UNSPECIFIED` | `str` | `` "symbol here takes a specifier, as `%hi` or `%lo`" `` | a symbol written bare in a row field that holds part of its value, which a specifier alone gives it |
| `SYNTAX` | `masc.core.syntax.Syntax` | `core_syntax.Syntax{...}` | the vendor syntax |

