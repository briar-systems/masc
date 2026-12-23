[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **set**

# masc.isa.wasm.set

the wasm set's registration record

one record for wasm32 and wasm64, which differ in their memories' address type: wasm64 enters memory64, and a
memarg's offset is as wide as its memory's address type, which the stream holds. its fixup kinds are the linking
convention's relocation types, each written at a padded site (`masc.isa.wasm.fixup`). wasm has no register file, no
relaxations, no fill and no call frames, and its timing is not guaranteed, as a later compiler schedules its code,
so constant-time code of it compiles with a warning (`ct.Timing.unguaranteed`).

Source: [`src/isa/wasm/set.mach`](../../../../src/isa/wasm/set.mach)

Uses types from [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `masc.core.set.Set` | `set.Set{...}` | the registration of wasm at both address widths |

