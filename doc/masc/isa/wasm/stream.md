[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **stream**

# masc.isa.wasm.stream

the state a wasm module's stream keeps across its instructions

wasm numbers its definitions in index spaces a module's fields fill, types, functions, tables, memories, globals,
tags, data and element segments, and a function's locals after its params, and counts a branch's target by the
blocks open around it. the state keeps each space's entries by the code of each one's type: a function's or a tag's
type index, a table's or a memory's address type, a global's or a local's value type. it keeps the function types,
the names a module's text gives its definitions, the label stack of the function being read and that function's
results.

whoever reads or writes a module's instructions in order makes and begins the stream, defines its spaces, enters
each function body and observes each instruction: block, loop, if and try_table push a label, the name the text
gave it pending when they are observed, and end pops one, the function body's last. a name resolves in its own
space, a label's to its depth counted from the innermost. a label keeps how many values a branch to it carries,
its block's results, a loop's params or the function's results, so the stack types an instruction's signature
names resolve to their counts under the labels open around it (`arity`).

Source: [`src/isa/wasm/stream.mach`](../../../../src/isa/wasm/stream.mach)

Uses types from [`masc.core.stream`](../../core/stream.md).

| Type | | |
| :--- | :--- | :--- |
| [`FuncType`](#functype) | `rec` | a function type, its params and its results by their value type codes |
| [`State`](#state) | `rec` | the stream's state |

| Functions | |
| :--- | :--- |
| [`space`](#space) | the code of the entry `index` names in space `at`, none past the space's end |
| [`count`](#count) | how many entries space `at` holds |
| [`address`](#address) | the bits of the address type of memory `index`, none for a memory the stream does not hold |
| [`define`](#define) | a new entry of space `at` of type code `code`, named `name` when it is not empty, its index |
| [`resolve`](#resolve) | the index `name` names in space `at`, a label's depth from the innermost block, none for a name it does not hold |
| [`spells`](#spells) | whether the name `name` spells is `held`, a name the stream keeps |
| [`find_type`](#find_type) | the first function type of `params` and `results`, none when the module defines none |
| [`add_type`](#add_type) | a new function type of `params` and `results`, named `name` when it is not empty, its type index |
| [`func_type`](#func_type) | the function type of type index `index`, none for one the module does not define |
| [`enter`](#enter) | the state entered into the body of a function of type `index`: its params its first locals, its results the function's, and its body the outermost block |
| [`enter_expression`](#enter_expression) | the state entered into a constant expression, as a global's initializer or a segment's offset: no locals, no results, and the expression the outermost block, which its `end` closes |
| [`name_local`](#name_local) | the name of local `index` of the function being read, as the text names its params, `name` empty for none |
| [`name_type`](#name_type) | the name of type `index`, which the text may spell before the type is added, as a type naming itself does, `name` empty for none |
| [`label`](#label) | the name the text gives the next block observed, as `block $l` names its label, empty for a block it names none |
| [`label_name`](#label_name) | the name of the label at depth `depth`, nil for an unnamed one or one past the stack |
| [`used`](#used) | the params and results of a type use, emptied, for its reader to fill |
| [`results`](#results) | the results of the function being read |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NAMED_TWICE` | `str` | `"name given twice in its index space"` |  |
| `NOT_OPEN` | `str` | `"end or else with no block open"` |  |
| `NO_TYPE` | `str` | `"function names a type index the module does not define"` |  |
| `NO_SPACE` | `str` | `"index space the set does not have"` |  |
| `NO_CLAUSE` | `str` | `"catch clause naming a tag the stream does not hold"` |  |
| `I32` | `u32` | `0x7F` | the value type codes of the i32 and i64 address types |
| `I64` | `u32` | `0x7E` |  |
| `HOOKS` | `masc.core.stream.Hooks` | `stream.Hooks{...}` | how a wasm module's stream keeps its state, its stack types spelled by the value types' names |

## Types

### FuncType

```mach
pub rec FuncType {
    params:  std.collections.vector.Vector[u32];
    results: std.collections.vector.Vector[u32];
}
```

a function type, its params and its results by their value type codes

### State

```mach
pub rec State {
    alloc:   *std.allocator.Allocator;
    spaces:  [10]std.collections.vector.Vector[u32];
    names:   [10]std.collections.map.Map[str, u32];
    types:   std.collections.vector.Vector[FuncType];
    labels:  std.collections.vector.Vector[Label];
    pending: str;
    results: std.collections.vector.Vector[u32];
    used:    FuncType;
}
```

the stream's state

| Field | Type | |
| :--- | :--- | :--- |
| `alloc` | `*std.allocator.Allocator` | what it lives in |
| `spaces` | `[10]std.collections.vector.Vector[u32]` | each space's entries, by the code of each one's type |
| `names` | `[10]std.collections.map.Map[str, u32]` | each space's names, each owned, by the index it names |
| `types` | `std.collections.vector.Vector[FuncType]` | the function types, by type index |
| `labels` | `std.collections.vector.Vector[Label]` | the label stack of the function being read, the innermost last |
| `pending` | `str` | the name the text gave the next block, nil for none |
| `results` | `std.collections.vector.Vector[u32]` | the results of the function being read |
| `used` | `FuncType` | the params and results a type use states, as the text reads them |

## Functions

### space

```mach
pub fun space(p: ptr, at: u16, index: u32) opt[u32]
```

the code of the entry `index` names in space `at`, none past the space's end

### count

```mach
pub fun count(p: ptr, at: u16) u32
```

how many entries space `at` holds

### address

```mach
pub fun address(p: ptr, index: u32) opt[u32]
```

the bits of the address type of memory `index`, none for a memory the stream does not hold

### define

```mach
pub fun define(p: ptr, at: u16, code: u32, name: View) res[u32, str]
```

a new entry of space `at` of type code `code`, named `name` when it is not empty, its index

### resolve

```mach
pub fun resolve(p: ptr, at: u16, name: View) opt[u32]
```

the index `name` names in space `at`, a label's depth from the innermost block, none for a name it does not hold

### spells

```mach
pub fun spells(p: ptr, name: View, held: str) bool
```

whether the name `name` spells is `held`, a name the stream keeps

### find_type

```mach
pub fun find_type(p: ptr, params: *u32, np: u32, results: *u32, nr: u32) opt[u32]
```

the first function type of `params` and `results`, none when the module defines none

### add_type

```mach
pub fun add_type(p: ptr, params: *u32, np: u32, results: *u32, nr: u32, name: View) res[u32, str]
```

a new function type of `params` and `results`, named `name` when it is not empty, its type index

### func_type

```mach
pub fun func_type(p: ptr, index: u32) opt[*FuncType]
```

the function type of type index `index`, none for one the module does not define

### enter

```mach
pub fun enter(p: ptr, index: u32) err[str]
```

the state entered into the body of a function of type `index`: its params its first locals, its results the
function's, and its body the outermost block

### enter_expression

```mach
pub fun enter_expression(p: ptr) err[str]
```

the state entered into a constant expression, as a global's initializer or a segment's offset: no locals, no
results, and the expression the outermost block, which its `end` closes

### name_local

```mach
pub fun name_local(p: ptr, index: u32, name: View) err[str]
```

the name of local `index` of the function being read, as the text names its params, `name` empty for none

### name_type

```mach
pub fun name_type(p: ptr, index: u32, name: View) err[str]
```

the name of type `index`, which the text may spell before the type is added, as a type naming itself does, `name` empty
for none

### label

```mach
pub fun label(p: ptr, name: View) err[str]
```

the name the text gives the next block observed, as `block $l` names its label, empty for a block it names none

### label_name

```mach
pub fun label_name(p: ptr, depth: u32) str
```

the name of the label at depth `depth`, nil for an unnamed one or one past the stack

### used

```mach
pub fun used(p: ptr) *FuncType
```

the params and results of a type use, emptied, for its reader to fill

### results

```mach
pub fun results(p: ptr) *std.collections.vector.Vector[u32]
```

the results of the function being read

