[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **codec**

# masc.isa.spirv.codec

the spir-v codec: the rows, their keys and dispatch, the field table and the stream

the rows and their dispatch are generated (gen_row, gen_dispatch), and the codec that names them is written here, so
the generated rows depend on the field kinds by index alone and the stream, which reads the rows, depends on no
codec. spir-v names no register, so its file holds none, and an instruction's encoding states no form.

Source: [`src/isa/spirv/codec.mach`](../../../../src/isa/spirv/codec.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md), [`masc.core.register`](../../core/register.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FILE` | `masc.core.register.File` | `register.File{...}` | the register file of a set that names no register |
| `CODEC` | `masc.core.dispatch.Codec` | `dispatch.Codec{...}` | spir-v's codec, whose file has no quantity an element width names |

