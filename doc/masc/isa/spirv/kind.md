[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **kind**

# masc.isa.spirv.kind

the spir-v field kinds by their index in the set's field table, its id spaces and its handle kinds

the generated rows name each field's kind and each id operand's space by these, and `masc.isa.spirv.field` holds
the table the indices point into, so the rows depend on no kind's code.

Source: [`src/isa/spirv/kind.mach`](../../../../src/isa/spirv/kind.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEAD` | `u16` | `0` | the kind of the lead word: the opcode in its low half and the word count the instruction's length gives in its high |
| `OPERAND` | `u16` | `1` | the kind of one whole operand, every value of a variadic one and its params or members, read by its shape |
| `EXTSET` | `u16` | `2` | the kind of an extended instruction's set operand, an id that must name an import of the row's set |
| `WORD` | `u16` | `3` | the kind of a fixed word, as OpSpecConstantOp's operation and an extended instruction's number |
| `IDS` | `u16` | `0` | the id space of every result id |
| `IMPORTS` | `u16` | `1` | the space of extended instruction set imports: an id OpExtInstImport defines names its set's import code there |
| `IMAGE` | `u8` | `1` | the handle kinds an id operand or result names, as `operand.Typed.handle`: an OpTypeImage, an OpTypeSampler, an OpTypeSampledImage, a pointer whose pointee is an OpTypeImage, as the Image of OpImageTexelPointer, or an OpTypeCooperativeMatrixKHR |
| `SAMPLER` | `u8` | `2` |  |
| `SAMPLED_IMAGE` | `u8` | `3` |  |
| `IMAGE_POINTER` | `u8` | `4` |  |
| `COOPERATIVE_MATRIX` | `u8` | `5` |  |

