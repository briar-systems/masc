[masc](../README.md) / [core](README.md) / **stream**

# masc.core.stream

the state a typed stream keeps across its instructions, and the spelling of its stack types

a machine set's instructions are read one at a time: what one means never
turns on another. a typed stream's do. spir-v types a literal by the result
type its id was defined with, so `OpConstant %int 5` writes the width
`OpTypeInt` gave %int, and wasm numbers functions, globals, locals and
memories in index spaces the module's earlier fields fill, and counts a
branch's target by the structured blocks open around it. the set states how
its stream keeps that as hooks, and a reader takes the stream's state from
the context it reads under (`state.Context.stream`), so every reader of one
stream sees what the instructions before it defined. a machine set states
no hooks and its contexts no stream.

a stack type is spelled by the set's type names, a type variable as `$` and
its number, an operand's type as the template hole `<n>`, those less the
last as `<n>-`, the function's results as `results` and the polymorphic
stack as `...`. the last two are reserved, so no type name spells them.

a typed stream's text states a module, never a section: spir-v text has no
section directive, and wasm text is one module of fields. its object
disassembles as the module its format builds from it (`Module`), which the
format lays out from the object's sections in its own order and converts
back to sections of the kinds and dispositions it gives them, so the text
states neither the order nor the kinds, and it is held to that module.

Source: [`src/core/stream.mach`](../../../src/core/stream.mach)

Uses types from [`masc.core.diagnostic`](diagnostic.md), [`masc.core.effect`](effect.md), [`masc.core.field`](field.md), [`masc.core.inst`](inst.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Name`](#name) | `rec` | a type of the set's own type language and its spelling, as wasm's i32 of code 0x7f |
| [`Names`](#names) | `rec` | names as a pointer to static rows and a count |
| [`Catch`](#catch) | `rec` | a catch clause of an instruction opening a catching block (`effect.CATCHES`) |
| [`Spaces`](#spaces) | `rec` | index spaces as a pointer to static set-local spaces (`operand.Typed.space`) and a count |
| [`Hooks`](#hooks) | `rec` | how a set keeps the state of a typed stream |
| [`Module`](#module) | `tag` | how a dialect's text states an object of its format: as the one module the format builds from it |
| [`Printed`](#printed) | `rec` | a module's own text |
| [`Read`](#read) | `rec` | a type read from text, and how many bytes of it it covers |

| Functions | |
| :--- | :--- |
| [`read`](#read-1) | the type `text` spells from `at`, as `spell` writes it, the longest name the set's names hold where several start there |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `POLYMORPHIC` | `str` | `"..."` | the spelling of the polymorphic stack |
| `RESULTS` | `str` | `"results"` | the spelling of the results of the function the stream is in |

## Types

### Name

```mach
pub rec Name {
    code: u32;
    name: str;
}
```

a type of the set's own type language and its spelling, as wasm's i32 of code 0x7f

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `u32` | the code `effect.TypeRef.fixed` holds |
| `name` | `str` | its spelling |

### Names

```mach
pub rec Names {
    at:  *Name;
    len: u32;
}
```

names as a pointer to static rows and a count

### Catch

```mach
pub rec Catch {
    depth:  u32;
    values: u32;
    every:  bool;
}
```

a catch clause of an instruction opening a catching block (`effect.CATCHES`)

| Field | Type | |
| :--- | :--- | :--- |
| `depth` | `u32` | the label it takes control to, by how many blocks out from the innermost open around the instruction it is |
| `values` | `u32` | how many values it leaves on the label's stack |
| `every` | `bool` | whether it takes every throw, so no block further out sees one this block's body raises |

### Spaces

```mach
pub rec Spaces {
    at:  *u16;
    len: u32;
}
```

index spaces as a pointer to static set-local spaces (`operand.Typed.space`) and a count

### Hooks

```mach
pub rec Hooks {
    types:   Names;
    make:    fun(*std.allocator.Allocator) res[ptr, std.allocator.Error];
    release: fun(*std.allocator.Allocator, ptr);
    begin:   fun(ptr);
    observe: fun(ptr, *masc.core.inst.Inst) err[masc.core.field.Refusal];
    width:   fun(ptr, u32) opt[u8];
    space:   fun(ptr, u16, u32) opt[u32];
    arity:   fun(ptr, *masc.core.inst.Inst, masc.core.effect.TypeRef, bool) opt[u32];
    catches: fun(ptr, *masc.core.inst.Inst, *std.collections.vector.Vector[Catch]) err[masc.core.field.Refusal];
    record:  fun(ptr, *masc.core.state.Context, *Object) err[Fail];
    ahead:   fun(ptr, View) err[str];
    locals:  Spaces;
}
```

how a set keeps the state of a typed stream. the state is the hooks' own, made by `make` and given to every other
hook, and a reader reaches it through its context

| Field | Type | |
| :--- | :--- | :--- |
| `types` | `Names` | the spellings of the set's stack types |
| `make` | `fun(*std.allocator.Allocator) res[ptr, std.allocator.Error]` | a new state, of a stream that has not begun |
| `release` | `fun(*std.allocator.Allocator, ptr)` | everything a state holds given back |
| `begin` | `fun(ptr)` | the state started on a new stream, as a spir-v module or a wasm function body, whose index spaces and labels it keeps from then on |
| `observe` | `fun(ptr, *masc.core.inst.Inst) err[masc.core.field.Refusal]` | what instruction `ins` defines added to the state, after it is read or written: a spir-v id's type, a wasm index space's entry or a structured block opened or closed. refused when the instruction breaks what the stream holds, as a block closed that is not open |
| `width` | `fun(ptr, u32) opt[u8]` | the width in bytes of a literal typed by id `id`, none for an id the stream has given no width |
| `space` | `fun(ptr, u16, u32) opt[u32]` | the entry `index` names in index space `space`, as its type's code, none for an index past the space's end |
| `arity` | `fun(ptr, *masc.core.inst.Inst, masc.core.effect.TypeRef, bool) opt[u32]` | how many values type `ref` of instruction `ins`'s signature stands for, popped when `pushed` is false, under the state as the instructions before `ins` leave it: one for a fixed type or a variable, the types an operand states, as a call's function type's params where popped and its results where pushed, a block type's or a label's types, and the results of the function the stream is in. none for the polymorphic stack, which stands for no count, and for an operand naming what the stream does not hold. nil for a stream whose rows state no signature |
| `catches` | `fun(ptr, *masc.core.inst.Inst, *std.collections.vector.Vector[Catch]) err[masc.core.field.Refusal]` | the catch clauses of instruction `ins`, which opens a catching block, onto `out` in the order it states them, under the state as the instructions before `ins` leave it, refused when one names what the stream does not hold. nil for a stream whose rows open no catching block |
| `record` | `fun(ptr, *masc.core.state.Context, *Object) err[Fail]` | the facts of the set's own that the object's format reads when it converts the neutral object, stated on the object built from the stream, from its state and under the object's context: spir-v's id space and the version its selection targets, or wasm's index spaces, whose entries name the sections and symbols the object holds by then. refused when the object takes no such fact, and the object is then not handed over. nil for a stream whose objects hold no facts of the set's, as a stream no builder writes |
| `ahead` | `fun(ptr, View) err[str]` | the text of one statement of the stream's source, every statement handed over before the first is read, so the stream reads a statement by what the statements after it spell: spir-v's numbered ids, which no name takes. refused when the state cannot hold what it sees. nil for a stream whose reading turns on nothing ahead |
| `locals` | `Spaces` | the index spaces whose entries belong to one activation of the function the stream is entered into, so its callees reach none of them, as wasm's locals. none leaves every entry within a callee's reach |

### Module

```mach
pub tag Module: u8 {
    stream:  fun(ptr, *Object) res[u64, Fail];
    printed: Printed;
}
```

how a dialect's text states an object of its format: as the one module the format builds from it. the format lays
the object's sections out into the module in its own order, mink's logical layout for spir-v and the specification's
section order for wasm, so the text follows it, and gives each section its kind and disposition again when it
converts the module the text reads back to, so the text states neither. the object's sections are not one for one
with the module, so the text is held to the module: the one the format builds from the object, and the one the text
reads back to, must be the same

| Case | Payload | |
| :--- | :--- | :--- |
| `stream` | `fun(ptr, *Object) res[u64, Fail]` | the module as the one section of its whole instruction stream, the shape the set's builder makes of the text: spir-v's instructions past its header. given the format's model of the module, it adds that section and the target the module states to an empty object, answering where the stream starts in the bytes the format writes of the module. the disassembler writes the section's statements as a machine set's and holds each to the stream's bytes at its place, so the module the text reads back to is the one it was written from |
| `printed` | `Printed` | the module's own text, which the set writes of the neutral object and reads back whole to one, as wasm's fields, held byte for byte to the module the format writes |

### Printed

```mach
pub rec Printed {
    print: fun(*Object, *masc.core.state.Context, *std.collections.vector.Vector[u8]) err[Fail];
    read:  fun(*std.allocator.Allocator, *u8, usize, masc.core.diagnostic.Position, *masc.core.state.Context, *Arch) res[Object, masc.core.diagnostic.Diagnostic];
}
```

a module's own text

| Field | Type | |
| :--- | :--- | :--- |
| `print` | `fun(*Object, *masc.core.state.Context, *std.collections.vector.Vector[u8]) err[Fail]` | the text of the module the neutral object holds onto the output, its instructions decoded under the context, whose stream it begins and fills, refused with its reason |
| `read` | `fun(*std.allocator.Allocator, *u8, usize, masc.core.diagnostic.Position, *masc.core.state.Context, *Arch) res[Object, masc.core.diagnostic.Diagnostic]` | the neutral object of the module for the architecture the text of `len` bytes, whose first byte is at the position, reads back to under the context, whose stream it begins and fills, refused where the text states no module of the format or one mink cannot state |

### Read

```mach
pub rec Read {
    ref: masc.core.effect.TypeRef;
    len: usize;
}
```

a type read from text, and how many bytes of it it covers

## Functions

### read

```mach
pub fun read(names: *Names, text: View, at: usize) opt[Read]
```

the type `text` spells from `at`, as `spell` writes it, the longest name the set's names hold where several start
there. none when no spelling starts there

