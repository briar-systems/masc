[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **set**

# masc.isa.spirv.set

the spir-v set's registration record

one architecture, mink's spirv, whose code enters spir-v 1.0: a module's OpCapability and OpExtension instructions
widen what it is read under from there, and a selection states the later version a module targets. spir-v has no
registers, no relocations a set binds, no call frames mink states and no timing, so the record names none of them.
its stream (`masc.isa.spirv.stream`) keeps the types and imports the instructions define, which its literals and
extended instructions read.

mink writes a module's capabilities, extensions, version, addressing model and memory model from the object, not
from its sections (mink's `mink.format.spirv.rules` and `mink.format.spirv.traits`), so the builder reads
OpCapability and OpExtension as the facts mink keys them by, and OpMemoryModel as the addressing and memory model
traits, which a module states once (spir-v 1.6, 2.4 "Logical Layout of a Module"). the version is the highest core
version the selection holds, unless the source states another.

Source: [`src/isa/spirv/set.mach`](../../../../src/isa/spirv/set.mach)

Uses types from [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `masc.core.set.Set` | `set.Set{...}` | the registration of spir-v |

