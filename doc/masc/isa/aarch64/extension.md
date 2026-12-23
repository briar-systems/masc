[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **extension**

# masc.isa.aarch64.extension

the aarch64 extension catalog and its +ext/-ext selection syntax

a row is an architecture version or a FEAT_* feature of the Arm Architecture Reference Manual for
A-profile, each named as the manual's feature model names it. the versions are rows so that a
constraint the manual conditions on a version, as "an Armv8.1 implementation with FEAT_AdvSIMD has
FEAT_RDM", is a combination like any other. a level armv8-a to armv9.N-a selects its version, which
closes to every feature the version makes mandatory: its plain implications are the features it makes
mandatory outright, and its combinations the ones it makes mandatory with others held.

the rows, their ids, implications, revisions, combinations and conflicts, the levels, the name index and
the extension names for the rows are generated, by gen aarch64 into gen_extension, from Arm's feature model
(Features.json of the AARCHMRS release vendored under gen/vendor/aarchmrs) and the feature names
(AArch64Features.td of the llvm-project revision vendored under gen/vendor/llvm-aarch64). how each
constraint of the model is read is gen/src/aarch64/feature.mach's, and gen_extension is never edited by
hand. the ids are gen_extension's: SVE, SME, FP and SIMD first, as the register
file names them, then the versions in order, then every other feature by name.

the levels close to what the manual makes mandatory: no version makes FEAT_FP or FEAT_AdvSIMD mandatory,
nor FEAT_SVE or FEAT_SVE2 at armv9-a, so `armv8-a` admits no floating-point instruction and
`armv8-a+fp+simd` admits them. a feature's revision is the version it is permitted from, which selection
does not enforce, so +sve is admitted at armv8-a.

the syntax reads a level and `+` and `-` modifiers, as `.arch` reads them.

the state code runs under is three axes, no rows: streaming, whether the processor is in streaming sve
mode, which `smstart` and `smstop` switch and under which the z and p registers are svl wide,
dit, PSTATE.DIT, whose timing guarantee `msr dit, #1` switches on, and nep, FPCR.NEP, which `msr fpcr`
switches.

Source: [`src/isa/aarch64/extension.mach`](../../../../src/isa/aarch64/extension.mach)

Uses types from [`masc.core.extension`](../../core/extension.md), [`masc.core.requirement`](../../core/requirement.md), [`masc.core.set`](../../core/set.md), [`masc.core.state`](../../core/state.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STREAMING_AXIS` | `u32` | `0` | the streaming axis, by its place among them |
| `AXES` | `masc.core.state.Axes` | `state.Axes{...}` |  |
| `STREAMING_OFF` | `masc.core.requirement.Id` | `gen_extension.COUNT` | the state atoms, numbered on from the extensions in axis order |
| `STREAMING_ON` | `masc.core.requirement.Id` | `STREAMING_OFF + 1` |  |
| `DIT_OFF` | `masc.core.requirement.Id` | `STREAMING_ON + 1` |  |
| `DIT_ON` | `masc.core.requirement.Id` | `DIT_OFF + 1` |  |
| `NEP_OFF` | `masc.core.requirement.Id` | `DIT_ON + 1` |  |
| `NEP_ON` | `masc.core.requirement.Id` | `NEP_OFF + 1` |  |
| `ARCH_COUNT` | `u32` | `3` | the architectures of the set and the state code of each enters, outside streaming mode with dit clear, as a process starts, and nep on, as nothing of the architecture establishes it clear |
| `ARCHES` | `[ARCH_COUNT]masc.core.set.Arch` | `[ARCH_COUNT]set.Arch{...}` |  |
| `SYNTAX` | `masc.core.extension.Syntax` | `extension.Syntax{...}` | how aarch64 selections are spelled, which state no revision, so the versioned spelling is the plain one |
| `CATALOG` | `masc.core.extension.Catalog` | `extension.Catalog{...}` | the aarch64 catalog: its features, versions, levels, conflicts and +ext/-ext syntax the base selection, nothing added, no version nor feature, is named `none`, as no -march or -mattr spelling names an empty set |

