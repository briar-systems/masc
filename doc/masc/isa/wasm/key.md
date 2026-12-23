[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **key**

# masc.isa.wasm.key

the wasm decode dispatch keys

a key reads an instruction's opcode without consuming it: its first byte, then, after a prefix byte, the index its
u32 holds. the generator splits its dispatch over the same two keys in this order (gen/src/isa/wasm.mach, KEYS). an
index longer than a u32's five bytes, or with bits past 32, is refused, so no overlong opcode dispatches.

Source: [`src/isa/wasm/key.mach`](../../../../src/isa/wasm/key.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEYS` | `[2]masc.core.dispatch.Key` | `[2]dispatch.Key{...}` | the runtime keys, in the generator's order |

