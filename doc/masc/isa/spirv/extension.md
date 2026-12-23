[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **extension**

# masc.isa.spirv.extension

the spir-v extension catalog and its selection

the rows are generated, by gen spirv into gen_extension, from SPIRV-Headers' core grammar: the core versions, each
implying the one before it, then every capability with the capabilities it depends on as its implications and its
further names as aliases, then every extension an availability names. a consumer names a handle there, as
`gen_extension.SHADER` or `gen_extension.SPV1_3`. a selection is a comma-separated list of their names,
as `spv1.3,Shader`, which a module's own OpCapability and OpExtension instructions then widen.

spir-v has no execution state a module switches: its addressing and memory models are an instruction of the module
itself, so the set has no axes.

Source: [`src/isa/spirv/extension.mach`](../../../../src/isa/spirv/extension.mach)

Uses types from [`masc.core.extension`](../../core/extension.md), [`masc.core.state`](../../core/state.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AXES` | `masc.core.state.Axes` | `state.NO_AXES` |  |
| `CATALOG` | `masc.core.extension.Catalog` | `extension.Catalog{...}` | the base selection, nothing added, no version nor capability, is named `none`, as spir-v's grammar and its tools name no such set |

