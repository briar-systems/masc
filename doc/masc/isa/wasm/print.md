[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **print**

# masc.isa.wasm.print

a wasm module read as mink's neutral object, printed as its text

the module is read through mink's facts (`mink.format.wasm.fact`): each type, import and definition by its entry,
a function's body and a data segment's bytes by the section its entry names, and the element segments, exports and
start function by the module's own facts. every field is written in the form the module reader
(`masc.isa.wasm.module`) reads back to the same object: each index by its number, each function's type by
`(type x)`, its locals and its instructions flat, one per line, each by the set's syntax under the stream the
module's index spaces fill, and each segment in its full form, so the reader makes the choices of its encoding the
module holds. a string is written by its printable bytes and `\hh` escapes. an instruction or a field the set
cannot print, or that mink's facts give no typed form of, is refused, and so is a relocatable object, whose symbols
and relocations the text format has no syntax for.

Source: [`src/isa/wasm/print.mach`](../../../../src/isa/wasm/print.mach)

Uses types from [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`module`](#module) | the text of the module `o` states onto `out`, mink's neutral object of it, its instructions decoded under `ctx`, whose stream it begins and fills |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MEMORY` | `str` | `"out of memory"` | why a module is not printed |
| `NO_SPACE` | `str` | `"the stream refused a module's index space"` |  |
| `UNENDED` | `str` | `"an expression or a body runs past its bytes with no end"` |  |
| `NO_FORM` | `str` | `"a module entry the text format has no form of"` |  |
| `REFUSED` | `str` | `"mink refused a fact of the module"` |  |
| `LINKED` | `str` | `"relocatable wasm object, whose symbols and relocations the WebAssembly text format has no syntax for"` |  |
| `TOO_MANY_LOCALS` | `str` | `"a function declares more locals than a local index can name"` |  |

## Functions

### module

```mach
pub fun module(o: *Object, ctx: *masc.core.state.Context, out: *std.collections.vector.Vector[u8]) err[Fail]
```

the text of the module `o` states onto `out`, mink's neutral object of it, its instructions decoded under `ctx`, whose
stream it begins and fills. a relocatable object is refused, since the text states a module and nothing of the linking
convention (WebAssembly tool conventions, Linking)

