[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **object**

# masc.isa.wasm.object

a wasm module made as mink's neutral object

a producer of wasm code, masc's module reader or mirl's wasm back end, states what a module holds through a `Module`
and finishes it into a neutral object, which mink writes as the format's module or object. it never builds mink's
wasm model nor encodes a type, a limit or a segment head: those are mink's to state, through
`mink.format.wasm.fact`. what the producer encodes is masc's: the instructions of a body and of a constant
expression.

the producer states each import and definition as it meets it, a function's body and a data segment's bytes as a
section of the object, and the element segments, exports, start function and data count of a module. `finish` adds
the entries in the order a module numbers them, every type the stream holds first, as an object's types are its first
entries, then the imports in the order they were stated, then the definitions of each space, functions, tables,
memories, globals and tags, then the data segments, and states each fact about them. an index a producer names, of a
function, table, memory or type, is the one its space gives the entry, so `finish` maps it to the entry once every
entry is added. a name is interned into the object as it is stated, once.

Source: [`src/isa/wasm/object.mach`](../../../../src/isa/wasm/object.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Span`](#span) | `rec` | bytes the module holds until `finish` states them |
| [`TableType`](#tabletype) | `rec` | a table |
| [`Global`](#global) | `rec` | a global |
| [`Desc`](#desc) | `tag` | what an import or a definition is |
| [`At`](#at) | `rec` | where an active segment's bytes go |
| [`Head`](#head) | `tag` | a data segment's head |
| [`Mode`](#mode) | `tag` | an element segment's mode |
| [`Items`](#items) | `tag` | an element segment's items |
| [`Element`](#element) | `rec` | an element segment |
| [`Module`](#module) | `rec` | a module being made |
| [`Placed`](#placed) | `rec` | where a data segment's bytes lie in the object, as a relocatable object's segment info states it |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a module of nothing, an object of `kind` for `arch` in `a`, which `dnit` gives back unless `finish` took it |
| [`dnit`](#dnit) | give back everything `m` holds, its object among it |
| [`hold`](#hold) | the `len` bytes at `data` held in the module's pool until `finish` |
| [`view`](#view) | the bytes `s` names, valid until the module holds more |
| [`import`](#import) | state an import of `desc` from the module `module` and field `field`, bytes that lie outside the object's names, as interning the one can move the names the other lies in |
| [`import_named`](#import_named) | state an import of `desc` from the module and field the object's names hold as `module` and `field` |
| [`define`](#define) | state a definition of `desc`, a defined function's body stated later with `body` |
| [`initialize`](#initialize) | state `init` as the initializer of the table defined at position `table` among the module's defined tables, its elements' constant expression read once every field is |
| [`defined_tables`](#defined_tables) | the number of tables the module defines, the position `initialize` names the next one by |
| [`body`](#body) | state the body of the defined function `k`, the `k`th the module defines, as the `len` bytes at `data`: its locals vector and its code, its end opcode included, a text section of the object, whose id it answers |
| [`segment`](#segment) | state a data segment of head `head` holding the `len` bytes at `data`, a section of the object placed as `at`, whose id it answers |
| [`element`](#element-1) | state an element segment, which the module then holds, its items among it |
| [`export`](#export) | state an export named `name`, bytes that lie outside the module's pool, of the entry `index` of the space of import kind `kind` |
| [`export_held`](#export_held) | state an export of the entry `index` of the space of import kind `kind`, named by the bytes `name` the module holds |
| [`start`](#start) | state the function `index` the module's start function |
| [`count_data`](#count_data) | state that the module writes a data count |
| [`finish`](#finish) | the object `m` states, its types those `stream` holds, which the caller takes and releases |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PLAIN` | `Placed` | `Placed{...}` | an unnamed data section of no alignment, as a module's segment lies in |

## Types

### Span

```mach
pub rec Span {
    at:  usize;
    len: usize;
}
```

bytes the module holds until `finish` states them

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `usize` | where they start in its pool |
| `len` | `usize` | how many they are |

### TableType

```mach
pub rec TableType {
    elem:   i64;
    limits: mink.format.wasm.fact.Limits;
    init:   opt[Span];
}
```

a table

| Field | Type | |
| :--- | :--- | :--- |
| `elem` | `i64` | the code of the reference type it holds |
| `limits` | `mink.format.wasm.fact.Limits` | its limits |
| `init` | `opt[Span]` | the constant expression a defined one's elements start as, its end opcode included, none where it states none |

### Global

```mach
pub rec Global {
    value:   i64;
    mutable: bool;
    init:    opt[Span];
}
```

a global

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `i64` | the code of its value type |
| `mutable` | `bool` | whether it is mutable |
| `init` | `opt[Span]` | the constant expression a defined one starts as, its end opcode included, none for an import |

### Desc

```mach
pub tag Desc: u8 {
    function:  u32;
    table:     TableType;
    memory:    mink.format.wasm.fact.Limits;
    global:    Global;
    exception: u32;
}
```

what an import or a definition is

| Case | Payload | |
| :--- | :--- | :--- |
| `function` | `u32` | a function of the type of that index |
| `table` | `TableType` | a table |
| `memory` | `mink.format.wasm.fact.Limits` | a memory of those limits, in pages |
| `global` | `Global` | a global |
| `exception` | `u32` | an exception tag of the function type of that index |

### At

```mach
pub rec At {
    index:  opt[u32];
    offset: Span;
}
```

where an active segment's bytes go

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `opt[u32]` | its memory or table, none to leave the first one's index unwritten |
| `offset` | `Span` | its offset's constant expression, its end opcode included |

### Head

```mach
pub tag Head: u8 {
    passive;
    active: At;
}
```

a data segment's head

| Case | Payload | |
| :--- | :--- | :--- |
| `passive` |  | one the module's code copies from |
| `active` | `At` | one copied into a memory when the module is instantiated |

### Mode

```mach
pub tag Mode: u8 {
    passive;
    active: At;
    declarative;
}
```

an element segment's mode

| Case | Payload | |
| :--- | :--- | :--- |
| `passive` |  | one the module's code copies from |
| `active` | `At` | one copied into a table when the module is instantiated |
| `declarative` |  | one that only declares the functions `ref.func` names |

### Items

```mach
pub tag Items: u8 {
    functions:   std.collections.vector.Vector[u32];
    expressions: std.collections.vector.Vector[Span];
}
```

an element segment's items

| Case | Payload | |
| :--- | :--- | :--- |
| `functions` | `std.collections.vector.Vector[u32]` | functions by their index |
| `expressions` | `std.collections.vector.Vector[Span]` | constant expressions, each with its end opcode |

### Element

```mach
pub rec Element {
    mode:  Mode;
    type:  i64;
    items: Items;
}
```

an element segment

| Field | Type | |
| :--- | :--- | :--- |
| `mode` | `Mode` | its mode |
| `type` | `i64` | the code of the reference type of its items |
| `items` | `Items` | its items |

### Module

```mach
pub rec Module {
    o:         Object;
    pool:      std.collections.vector.Vector[u8];
    imports:   std.collections.vector.Vector[Stated];
    functions: std.collections.vector.Vector[Stated];
    tables:    std.collections.vector.Vector[Stated];
    memories:  std.collections.vector.Vector[Stated];
    globals:   std.collections.vector.Vector[Stated];
    tags:      std.collections.vector.Vector[Stated];
    segments:  std.collections.vector.Vector[Segment];
    elements:  std.collections.vector.Vector[Element];
    exports:   std.collections.vector.Vector[Export];
    start:     opt[u32];
    counted:   bool;
}
```

a module being made

| Field | Type | |
| :--- | :--- | :--- |
| `o` | `Object` | the object the module becomes |
| `pool` | `std.collections.vector.Vector[u8]` | the bytes of names and expressions stated until `finish` |
| `imports` | `std.collections.vector.Vector[Stated]` | the imports, in the order they were stated |
| `functions` | `std.collections.vector.Vector[Stated]` | the functions it defines, in the order they were stated, as the definitions of every space are |
| `tables` | `std.collections.vector.Vector[Stated]` | the tables it defines |
| `memories` | `std.collections.vector.Vector[Stated]` | the memories it defines |
| `globals` | `std.collections.vector.Vector[Stated]` | the globals it defines |
| `tags` | `std.collections.vector.Vector[Stated]` | the exception tags it defines |
| `segments` | `std.collections.vector.Vector[Segment]` | the data segments, in the order they were stated |
| `elements` | `std.collections.vector.Vector[Element]` | the element segments, in the order they were stated |
| `exports` | `std.collections.vector.Vector[Export]` | the exports, in the order they were stated |
| `start` | `opt[u32]` | the start function's index, none for none |
| `counted` | `bool` | whether the module states a data count |

### Placed

```mach
pub rec Placed {
    name:  opt[View];
    kind:  *mink.model.section.Kind;
    flags: mink.model.section.Flags;
    align: u64;
}
```

where a data segment's bytes lie in the object, as a relocatable object's segment info states it

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `opt[View]` | its section's name, none for an unnamed one as a module's are |
| `kind` | `*mink.model.section.Kind` | the section's kind |
| `flags` | `mink.model.section.Flags` | the section's flags |
| `align` | `u64` | the section's alignment |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, arch: *mink.catalog.arch.Arch, kind: *mink.catalog.kind.Kind) Module
```

a module of nothing, an object of `kind` for `arch` in `a`, which `dnit` gives back unless `finish` took it

### dnit

```mach
pub fun dnit(m: *Module)
```

give back everything `m` holds, its object among it

### hold

```mach
pub fun hold(m: *Module, data: *u8, len: usize) res[Span, Fail]
```

the `len` bytes at `data` held in the module's pool until `finish`. they lie outside the pool, which holding them may
move

### view

```mach
pub fun view(m: *Module, s: Span) View
```

the bytes `s` names, valid until the module holds more

### import

```mach
pub fun import(m: *Module, module: View, field: View, desc: Desc) err[Fail]
```

state an import of `desc` from the module `module` and field `field`, bytes that lie outside the object's names, as
interning the one can move the names the other lies in. a caller that holds the names states them with `import_named`

### import_named

```mach
pub fun import_named(m: *Module, module: Id[Name], field: Id[Name], desc: Desc) err[Fail]
```

state an import of `desc` from the module and field the object's names hold as `module` and `field`

### define

```mach
pub fun define(m: *Module, desc: Desc) err[Fail]
```

state a definition of `desc`, a defined function's body stated later with `body`

### initialize

```mach
pub fun initialize(m: *Module, table: u32, init: Span) err[Fail]
```

state `init` as the initializer of the table defined at position `table` among the module's defined tables, its
elements' constant expression read once every field is

### defined_tables

```mach
pub fun defined_tables(m: *Module) u32
```

the number of tables the module defines, the position `initialize` names the next one by

### body

```mach
pub fun body(m: *Module, k: usize, data: *u8, len: usize) res[Id[mink.model.object.Section], Fail]
```

state the body of the defined function `k`, the `k`th the module defines, as the `len` bytes at `data`: its locals
vector and its code, its end opcode included, a text section of the object, whose id it answers

### segment

```mach
pub fun segment(m: *Module, head: Head, at: Placed, data: *u8, len: usize) res[Id[mink.model.object.Section], Fail]
```

state a data segment of head `head` holding the `len` bytes at `data`, a section of the object placed as `at`, whose
id it answers

### element

```mach
pub fun element(m: *Module, el: Element) err[Fail]
```

state an element segment, which the module then holds, its items among it

### export

```mach
pub fun export(m: *Module, name: View, kind: u8, index: u32) err[Fail]
```

state an export named `name`, bytes that lie outside the module's pool, of the entry `index` of the space of import
kind `kind`. a caller whose name the module holds states it with `export_held`

### export_held

```mach
pub fun export_held(m: *Module, name: Span, kind: u8, index: u32) err[Fail]
```

state an export of the entry `index` of the space of import kind `kind`, named by the bytes `name` the module holds

### start

```mach
pub fun start(m: *Module, index: u32)
```

state the function `index` the module's start function

### count_data

```mach
pub fun count_data(m: *Module)
```

state that the module writes a data count

### finish

```mach
pub fun finish(m: *Module, stream: ptr) res[Object, Fail]
```

the object `m` states, its types those `stream` holds, which the caller takes and releases. `m` holds nothing after
it, whether or not it is refused

