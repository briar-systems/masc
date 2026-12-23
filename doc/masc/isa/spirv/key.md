[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **key**

# masc.isa.spirv.key

the spir-v decode dispatch keys

a key reads one word of an instruction without consuming it: the opcode in the lead word's low half, then for
OpSpecConstantOp the operation its fourth word holds, and for an extended instruction the import code the stream
names its set id by and the instruction number its fifth word holds. the generator splits its dispatch over the same
four keys in this order (gen/src/isa/spirv.mach, KEYS), each a word of its own. a key past the instruction's word
count is refused, so the dispatch never reads the next instruction's words as this one's.

Source: [`src/isa/spirv/key.mach`](../../../../src/isa/spirv/key.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEYS` | `[4]masc.core.dispatch.Key` | `[4]dispatch.Key{...}` | the runtime keys, in the generator's order |

