[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **extension**

# masc.isa.wasm.extension

the wasm feature catalog and its selection

the rows are generated, by gen wasm's catalog generator into gen_extension, from masc's own catalog under
gen/data/wasm/features: every feature of the WebAssembly Specification release 3.0 and the threads proposal, by
its feature name, with the implications a source states, and the levels wasm1, wasm2 and wasm3. a consumer names a handle there, as `gen_extension.SIMD128`. a
selection is a comma-separated list of their names, as `wasm2,tail-call`.

wasm has no execution state code switches: the width of an address is a memory's own type, so the set has no axes.

Source: [`src/isa/wasm/extension.mach`](../../../../src/isa/wasm/extension.mach)

Uses types from [`masc.core.extension`](../../core/extension.md), [`masc.core.state`](../../core/state.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AXES` | `masc.core.state.Axes` | `state.NO_AXES` |  |
| `CATALOG` | `masc.core.extension.Catalog` | `extension.Catalog{...}` | the base selection, nothing added, is named by the processor `mvp`, a level of no members |

