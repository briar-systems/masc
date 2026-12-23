[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **extension**

# masc.isa.x86.extension

the x86 extension catalog, its levels and its selection

the rows, their handles, implications and revisions, the levels, the combination and the name index are generated, by
gen x86 into gen_extension, from the records of gen/data/x86/extensions, where a row is a feature a selection holds,
each implication's source is cited, and the sources are named at their revisions. a consumer names a
handle there, as `gen_extension.AVX2`, the state values' among them, as `gen_extension.WIDTH_64`.

the code width is execution state, not a row: the axis width of 16, 32 and 64 bits, which code
switches (`.code16`, `.code32`, `.code64`), so a register or instruction that exists at one width
requires its state value, as rax requires width=64. doitm, the data operand independent timing
mode of IA32_UARCH_MISC_CTL (SDM Volume 1, 18.1), is the other axis, which the operating system
sets and code does not switch

Source: [`src/isa/x86/extension.mach`](../../../../src/isa/x86/extension.mach)

Uses types from [`masc.core.extension`](../../core/extension.md), [`masc.core.set`](../../core/set.md), [`masc.core.state`](../../core/state.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AXES` | `masc.core.state.Axes` | `state.Axes{...}` |  |
| `ARCHES` | `[2]masc.core.set.Arch` | `[2]set.Arch{...}` | the architectures of x86 and the width code of each is entered at, which code may switch: i386's 32 bits, or 16 under i386's code16 environment, and x86_64's 64, so x86_64 code is entered at width=64 and `.code32` within it is width=32 |
| `CATALOG` | `masc.core.extension.Catalog` | `extension.Catalog{...}` | the x86 catalog: its extensions, levels and combinations, selected as `name,name,...` the base selection, nothing added, is named `i386`, the base architecture of the intel sdm with no extension added |

