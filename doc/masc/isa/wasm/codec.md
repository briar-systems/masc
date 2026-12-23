[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **codec**

# masc.isa.wasm.codec

the wasm codec: its field kinds, its rows and their dispatch, and the stream its instructions read through

wasm has no register file, so its operands name none and its codec states none. an instruction is its opcode byte,
a prefixed one's index after its prefix as a u32 LEB128, and its immediates, each a field of its own kind
(`masc.isa.wasm.field`), so an instruction's length is what its fields read.

Source: [`src/isa/wasm/codec.mach`](../../../../src/isa/wasm/codec.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CODEC` | `masc.core.dispatch.Codec` | `dispatch.Codec{...}` |  |

