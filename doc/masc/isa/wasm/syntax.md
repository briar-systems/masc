[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **syntax**

# masc.isa.wasm.syntax

the wasm instruction text, the WebAssembly text format's plain instructions

every row's template and the index by mnemonic are generated (gen_syntax): an instruction is its mnemonic and its
immediates in the order the text spells them, an index the text may leave out written only when it is not 0, a
memarg's `offset=` and `align=` only when they are not 0 and the natural alignment. what is written here is how the
values are spelled (WebAssembly Specification release 3.0, tag wg-3.0, 6.0-text.lexical, 6.1-text.values,
6.2-text.types and 6.3-text.instructions): an index by its number or a `$` name its space holds in the stream, a
label by its depth or the name of a block around it, a type use `(type x)` with or without its params and results
or by them alone, an integer in decimal or after `0x` with `_` between digits, a float (`masc.isa.wasm.float`), a
value type by its name or `(ref null? <heap type>)`, a heap type by its name or an index, and a block type
`(result t)` or a type use, after the `$` name a block's label takes. names resolve through the context's stream,
which a module's reader defines, so with no stream only numbers read.

a label's name and the end of a block are a function body's structure, which its reader keeps (`masc.isa.wasm.body`):
a name after `end` or `else` is its to check, and the name after `block` is pending in the stream until the stream
observes the block. folded instructions are the body reader's to unfold.

Source: [`src/isa/wasm/syntax.mach`](../../../../src/isa/wasm/syntax.mach)

Uses types from [`masc.core.diagnostic`](../../core/diagnostic.md), [`masc.core.field`](../../core/field.md), [`masc.core.row`](../../core/row.md), [`masc.core.syntax`](../../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`natural`](#natural) | the magnitude the digits from `at` to `end` of `text` spell, hex after `0x`, `_` between digits, refused past `most` |
| [`index_read`](#index_read) | the index the token at the position names in space `space`: a number, or a `$` name the stream holds |
| [`type_use`](#type_use) | a type use: `(type x)`, then its params and results, which with no `(type x)` name the first type the stream defines of them, and which with one must be that type's |
| [`valtype_read`](#valtype_read) | a value type: its name, or `(ref null? <heap type>)`, held as its byte and a heap type above it |
| [`valtype_write`](#valtype_write) | the value type `v` written by its name, or a reference of byte `ref` or `ref null` as `(ref null? <heap type>)` |
| [`imply`](#imply) | the type row `row_`'s type use implies added to the stream when the stream defines no type of its params and results, read from the text after the row's mnemonic, so a module's reader adds each in the order its text gives them |
| [`row_named`](#row_named) | the first row the syntax's index spells by the mnemonic `name`, none when no instruction is |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_INDEX` | `str` | `` "expected an index, a number or a `$` name" `` |  |
| `UNNAMED` | `str` | `"a name resolves only within a module's stream"` |  |
| `UNKNOWN` | `str` | `"name its index space does not hold"` |  |
| `NO_NUMBER` | `str` | `"malformed integer"` |  |
| `RANGE` | `str` | `"integer out of range"` |  |
| `NO_TYPE` | `str` | `"expected a value type"` |  |
| `NO_HEAP` | `str` | `"expected a heap type"` |  |
| `NO_CLOSE` | `str` | `` "expected `)`" `` |  |
| `NO_USE` | `str` | `"type use's params and results the module defines no type of"` |  |
| `MISMATCH` | `str` | `"type use's params or results differ from its type's"` |  |
| `NO_SHAPE` | `str` | `"expected a v128 shape, i8x16, i16x8, i32x4, i64x2, f32x4 or f64x2"` |  |
| `NO_CATCH` | `str` | `"expected a catch clause"` |  |
| `NO_FOLLOWER` | `str` | `"index read only before another operand"` |  |
| `SYNTAX` | `masc.core.syntax.Syntax` | `core_syntax.Syntax{...}` | the WebAssembly text format's instructions |

## Functions

### natural

```mach
pub fun natural(text: *u8, at: usize, end: usize, most: u64) res[u64, str]
```

the magnitude the digits from `at` to `end` of `text` spell, hex after `0x`, `_` between digits, refused past `most`

### index_read

```mach
pub fun index_read(r: *masc.core.syntax.Reader, space: u16) res[u32, masc.core.diagnostic.Diagnostic]
```

the index the token at the position names in space `space`: a number, or a `$` name the stream holds

### type_use

```mach
pub fun type_use(r: *masc.core.syntax.Reader, empty_ok: bool, adds: bool, names: *std.collections.vector.Vector[View]) res[opt[u32], masc.core.diagnostic.Diagnostic]
```

a type use: `(type x)`, then its params and results, which with no `(type x)` name the first type the stream defines
of them, and which with one must be that type's. none for no type use at all where `empty_ok`. where `adds`, a type
use of params and results the stream defines no type of adds one after the last, as a module's text implies it.
each param's name onto `names` when it is not nil, an unnamed one's as empty

### valtype_read

```mach
pub fun valtype_read(r: *masc.core.syntax.Reader) res[i64, masc.core.diagnostic.Diagnostic]
```

a value type: its name, or `(ref null? <heap type>)`, held as its byte and a heap type above it

### valtype_write

```mach
pub fun valtype_write(w: *masc.core.syntax.Writer, v: i64) err[masc.core.field.Refusal]
```

the value type `v` written by its name, or a reference of byte `ref` or `ref null` as `(ref null? <heap type>)`

| Parameter | |
| :--- | :--- |
| `w` | the writer |
| `v` | masc's code of the value type, its byte and a reference's heap type above it |
| **returns** | a refusal for a code or a heap type the set spells no name of, or for the writer's storage refused |

### imply

```mach
pub fun imply(r: *masc.core.syntax.Reader, row_: *masc.core.row.Row) err[masc.core.diagnostic.Diagnostic]
```

the type row `row_`'s type use implies added to the stream when the stream defines no type of its params and
results, read from the text after the row's mnemonic, so a module's reader adds each in the order its text gives
them. a row of no type use implies none, and a block type of one value type none

### row_named

```mach
pub fun row_named(name: View) opt[u32]
```

the first row the syntax's index spells by the mnemonic `name`, none when no instruction is

