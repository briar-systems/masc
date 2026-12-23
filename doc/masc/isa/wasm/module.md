[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **module**

# masc.isa.wasm.module

a wasm module read from its text into mink's neutral object

a module's text is `(module $id? field*)`, or its fields alone (WebAssembly Specification release 3.0, tag wg-3.0,
6.3-text.modules.spectec). its identifiers name entries of index spaces every field fills, so a field may name what
a later one defines: the reader takes the fields in passes.
  - the names of the type fields, so a type may name itself, then the type fields, so a type is numbered in its
    field's order
  - each definition and import in text order, its index in its space and its type, and the types its type uses
    imply added after the last as the text gives them: a function's own, then those of its body's instructions
    (`masc.isa.wasm.body.imply`)
  - the exports in text order, an inline `(export "n")` as the export field it abbreviates, and the start function
  - each global's and table's initializer and each segment's offset and items, in their index order
  - the function bodies, each read through the stream entered at its function
an inline `(import "m" "n")` is the import it abbreviates, a table's inline `(elem ...)` the table of as many
entries and an active segment of them right after it, and a memory's inline `(data ...)` the memory of as many pages
and an active segment of it. an import after a function, table, memory, global or tag the module defines is refused,
since a space numbers its imports first.

the module is stated through `masc.isa.wasm.object` as each entry is read, and finished into mink's neutral object,
which mink writes as the module. where the binary leaves a choice the text does not make, the reader makes it: an
active element segment writes its table's index for a table other than the first or for items of a type other than
funcref, and its items as expressions unless they are a list of function indices, and an active data segment writes its
memory's index for a memory other than the first. a module writes its data count where a body names a data segment.
what mink's facts cannot state is refused, never skipped: a type of the gc proposal and a memory's page size.

the text is the module's own form (`MODULE`): the printer (`masc.isa.wasm.print`) writes the fields of a module read
as mink's neutral object, and this reader reads them back to one, which mink writes to the same bytes.

Source: [`src/isa/wasm/module.mach`](../../../../src/isa/wasm/module.mach)

Uses types from [`masc.core.diagnostic`](../../core/diagnostic.md), [`masc.core.state`](../../core/state.md), [`masc.core.stream`](../../core/stream.md).

| Functions | |
| :--- | :--- |
| [`read`](#read) | the module the `len` bytes of `source` spell, read under `ctx`, whose stream it begins and fills, as mink's neutral object of a module for `arch`, which the caller releases |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOT_A_FIELD` | `str` | `"expected a module field"` | the refusals of a module's text |
| `UNREAD_FIELD` | `str` | `"module field the text format does not define"` |  |
| `GC_TYPE` | `str` | `"type of the gc proposal, which the set has no rows of"` |  |
| `NO_FUNC_TYPE` | `str` | `` "expected `(func` and its params and results" `` |  |
| `NOT_CLOSED` | `str` | `` "expected `)`" `` |  |
| `NO_STRING` | `str` | `"expected a string"` |  |
| `BAD_ESCAPE` | `str` | `"malformed string escape"` |  |
| `NO_LIMIT` | `str` | `"expected a size"` |  |
| `LIMIT_RANGE` | `str` | `"size past its address type's range"` |  |
| `NO_EXTERN` | `str` | `` "expected `(func`, `(table`, `(memory`, `(global` or `(tag` and an index" `` |  |
| `TYPE_RANGE` | `str` | `"type index past what the stream's code of a value type holds"` |  |
| `NO_REFTYPE` | `str` | `"expected a reference type"` |  |
| `AFTER_MODULE` | `str` | `"text after the module"` |  |
| `PAGE_SIZE` | `str` | `"memory page size, which is no wasm 3.0 feature"` |  |
| `TWO_STARTS` | `str` | `"module with two start functions"` |  |
| `LATE_IMPORT` | `str` | `"import after a function, table, memory, global or tag the module defines"` |  |
| `NO_ITEM` | `str` | `"expected an element segment's item"` |  |
| `NOT_TEXT` | `str` | `"module of binary or quoted text, which is no module text"` |  |
| `FAILED` | `str` | `"the module's object does not take this field"` |  |
| `UNFINISHED` | `str` | `"the object does not finish the module"` |  |
| `MODULE` | `masc.core.stream.Module` | `stream.Module.printed{...}` | a module's text, its fields, read here and printed by `masc.isa.wasm.print` |

## Functions

### read

```mach
pub fun read(a: *std.allocator.Allocator, source: *u8, len: usize, origin: masc.core.diagnostic.Position, ctx: *masc.core.state.Context, arch: *mink.catalog.arch.Arch) res[mink.model.object.Object, masc.core.diagnostic.Diagnostic]
```

the module the `len` bytes of `source` spell, read under `ctx`, whose stream it begins and fills, as mink's neutral
object of a module for `arch`, which the caller releases

| Parameter | |
| :--- | :--- |
| `origin` | the position of the text's first byte |

