[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **extension**

# masc.isa.riscv.extension

the riscv extension catalog and its isa string syntax

the rows, their handles, implications and revisions, the levels, the conflicts, the combinations and the name index
are generated, by gen riscv into gen_extension, from the records of gen/data/riscv/extensions, where each source is
cited. a consumer names a handle there, as `gen_extension.ZBA`, the state values' among them, as
`gen_extension.XLEN_64`.

one set serves rv32 and rv64 and both bases: the width and the base are
execution state, the axes xlen and base, not extensions. an isa string
states both, `rv32` or `rv64` its xlen and `i` or `e` its base, and a row
that exists at one width requires the width's state value. the e base holds
the i row's instructions on x0 to x15 alone, so it is a base value and no
catalog row: `e` names no extension, and the e base's instructions are the
i rows less the registers base=e does not have.

an isa string is read and spelled in the canonical order of mink's grammar of
it (src/unpriv/naming.adoc): the single letters in the grammar's order, then
the multi-letter extensions by their prefix, a z extension by the rank of
its second letter and then by name. the grammar is the one mink's riscv
family holds.

Source: [`src/isa/riscv/extension.mach`](../../../../src/isa/riscv/extension.mach)

Uses types from [`masc.core.extension`](../../core/extension.md), [`masc.core.state`](../../core/state.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AXES` | `masc.core.state.Axes` | `state.Axes{...}` |  |
| `SYNTAX` | `masc.core.extension.Syntax` | `extension.Syntax{...}` | how riscv selections are spelled |
| `CATALOG` | `masc.core.extension.Catalog` | `extension.Catalog{...}` | the riscv catalog: its extensions, levels, conflicts and isa string syntax the base selection, nothing added, no xlen nor base, is named `none`, as no isa string names an empty set |

