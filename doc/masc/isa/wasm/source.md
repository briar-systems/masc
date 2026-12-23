[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **source**

# masc.isa.wasm.source

the source facts of wasm's text format

a module's text is its own reader's (`masc.isa.wasm.module`), which keeps a function body's instructions in the
stream's order. what the shared source reader states of wasm is its line comment `;;`, and its
text's reader passes its comments and strings for a reader of an inline block's braces. wasm has no statement
separator within a line and no data directives, and its instructions widen nothing.

Source: [`src/isa/wasm/source.mach`](../../../../src/isa/wasm/source.mach)

Uses types from [`masc.core.source`](../../core/source.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `masc.core.source.Source` | `source.Source{...}` |  |

