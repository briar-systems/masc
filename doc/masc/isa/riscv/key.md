[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **key**

# masc.isa.riscv.key

the risc-v decode dispatch keys

a key is a range of an instruction's bits, read without consuming them. the
generator reads the keys from the keys topic of its riscv overlay
(gen/data/riscv/keys.txt), each citing the format field it is, builds the
dispatch over them, and writes their positions and names as gen_key. the runtime keys read the same positions. a key within
the low sixteen bits reads two bytes, so a compressed instruction at the end
of a stream is never read past, and any other key reads four. no key reads
the context: a row the context does not hold is refused by its requirement,
as the all-zero word is c.unimp under zca and illegal without it

Source: [`src/isa/riscv/key.mach`](../../../../src/isa/riscv/key.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEYS` | `[15]masc.core.dispatch.Key` | `[15]dispatch.Key{...}` | the runtime keys, one per position and in its order, under the names the generator writes |

