[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **set**

# masc.isa.riscv.set

the risc-v set's registration record

one record for both widths and both bases: each architecture enters its xlen and base, the
catalog's rows admit a width by their requirements, and the register file
scales by the context. the record only names the pieces, each the owner of
its own tables.

Source: [`src/isa/riscv/set.mach`](../../../../src/isa/riscv/set.mach)

Uses types from [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `masc.core.set.Set` | `set.Set{...}` | the registration of risc-v at both widths, on the i base and the e base |

