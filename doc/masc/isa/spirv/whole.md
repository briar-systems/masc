[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **whole**

# masc.isa.spirv.whole

a spir-v module as its text states it, its instruction stream

the text is a module's instructions in module order, and states no section, no header and no id bound: the
header's version is the target the selection states, its generator the tool that wrote the module, and its bound
follows from the ids. masc's builder makes one section of the stream from that text, and mink builds the module
from it, writing the capabilities, extensions and memory model from the object's facts and traits where the logical
layout puts them, so the module mink builds from any object of the format is one section again: its instructions in
order, those mink writes from the object among them, each word in the byte order the builder writes. the header's
version is the object's version trait, which the text does not state.

Source: [`src/isa/spirv/whole.mach`](../../../../src/isa/spirv/whole.mach)

Uses types from [`masc.core.stream`](../../core/stream.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MODULE` | `masc.core.stream.Module` | `stream.Module.stream{...}` | a spir-v module's text, its instruction stream |

