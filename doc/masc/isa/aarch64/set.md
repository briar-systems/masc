[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **set**

# masc.isa.aarch64.set

the aarch64 set's registration record

one record for aarch64, arm64e and arm64ec: each architecture enters outside streaming mode with dit clear, the catalog's rows admit a
selection by their requirements, and the register file scales z and p by the streaming state. code switches dit itself
with the rows gen_switch states. the record only names the pieces, each the owner of its own tables.

Source: [`src/isa/aarch64/set.mach`](../../../../src/isa/aarch64/set.mach)

Uses types from [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `masc.core.set.Set` | `set.Set{...}` | the registration of aarch64 |

