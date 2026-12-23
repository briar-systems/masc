[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **stream**

# masc.isa.spirv.stream

the state a spir-v module's stream keeps across its instructions

spir-v types a literal by the result type its id was defined with, and an extended instruction by the set its set
operand's import names, so a reader of one instruction asks what the instructions before it defined. the state
keeps every id's type, the width and class of every integer and float type OpTypeInt and OpTypeFloat define, the
ieee 754 format each float type's literals round to, the import code of every set OpExtInstImport imports, the text names of ids a module's source spells by name, and whether the module declares the Linkage capability.
`observe` adds what each instruction defines, refusing an id defined twice, and a module's reader asks `width`, `space`
and the scalar of an id.

a source spells an id `%n` by its number or `%name` by a name: a
number is its id, and a name, at its first sight, takes the lowest id no number of the text spells and no name took.
the stream sees every statement of its text before it reads one (`ahead`), so it knows every number the text spells,
and a number naming an id a name took is refused only in a text read without its statements seen ahead.

Source: [`src/isa/spirv/stream.mach`](../../../../src/isa/spirv/stream.mach)

Uses types from [`masc.core.operand`](../../core/operand.md), [`masc.core.stream`](../../core/stream.md), [`masc.syntax.float`](../../syntax/float.md).

| Type | | |
| :--- | :--- | :--- |
| [`Class`](#class) | `def` | what a scalar type's literals are |
| [`Scalar`](#scalar) | `rec` | a scalar type |
| [`State`](#state) | `rec` | the stream's state |

| Functions | |
| :--- | :--- |
| [`float_format`](#float_format) | the encoding the literals of a float type of `bits` round to, as its OpTypeFloat's FPEncoding operand `encoding` states it, none for an encoding or a width masc rounds to none: binary16, binary32 and binary64 are a float type of no encoding, BFloat16KHR is bfloat16 and Float8E4M3EXT and Float8E5M2EXT ocp float8's e4m3 and e5m2 |
| [`scalar`](#scalar-1) | the scalar type `id` is, or the scalar type of the value `id` names, none for neither |
| [`width`](#width) | the bytes of whole words a literal of the scalar type `id` is, or of the type of the value it names, none for an id of no scalar type or one wider than a literal holds |
| [`space`](#space) | the import code of the set id `index` imports, in the imports space, or the type of id `index` in the id space |
| [`numbered`](#numbered) | the id the source's `%` and number `n` spells, refused where a name took it or it is 0 |
| [`named`](#named) | the id the source's `%` and `name` spells, at its first sight the lowest id no number spells and no name took |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEFINED_TWICE` | `str` | `"id defined twice"` |  |
| `NAMED_ID` | `str` | `"id a name already took"` |  |
| `NO_ID` | `str` | `"id 0 names nothing"` |  |
| `INTEGER` | `Class` | `0` |  |
| `SIGNED` | `Class` | `1` |  |
| `FLOAT` | `Class` | `2` |  |
| `E4M3` | `masc.syntax.float.Encoding` | `float.Encoding{...}` | ocp float8 e4m3 and e5m2, SPV_EXT_float8's Float8E4M3EXT and Float8E5M2EXT |
| `E5M2` | `masc.syntax.float.Encoding` | `float.Encoding{...}` |  |
| `HOOKS` | `masc.core.stream.Hooks` | `stream.Hooks{...}` | how a spir-v module's stream keeps its state |

## Types

### Class

```mach
pub def Class: u8
```

what a scalar type's literals are

| Field | Type | |
| :--- | :--- | :--- |
| `INTEGER` |  | an unsigned integer |
| `SIGNED` |  | a signed integer, its literals sign-extended to whole words |
| `FLOAT` |  | a float, its literals rounded to its format |

### Scalar

```mach
pub rec Scalar {
    bits:   u32;
    class:  Class;
    format: opt[masc.syntax.float.Encoding];
}
```

a scalar type

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `u32` | its width in bits |
| `class` | `Class` | what its literals are |
| `format` | `opt[masc.syntax.float.Encoding]` | the encoding a float's literals round to, none for an integer or a float masc rounds to none |

### State

```mach
pub rec State {
    alloc:   *std.allocator.Allocator;
    defined: std.collections.map.Map[u32, u32];
    scalars: std.collections.map.Map[u32, Scalar];
    imports: std.collections.map.Map[u32, u32];
    names:   std.collections.map.Map[str, u32];
    named:   std.collections.map.Map[u32, bool];
    spelled: std.collections.map.Map[u32, bool];
    next:    u32;
    top:     u32;
    linkage: bool;
}
```

the stream's state

| Field | Type | |
| :--- | :--- | :--- |
| `alloc` | `*std.allocator.Allocator` | what it lives in |
| `defined` | `std.collections.map.Map[u32, u32]` | every defined id's type id, 0 for an id defined with no type |
| `scalars` | `std.collections.map.Map[u32, Scalar]` | every integer and float type, by its id |
| `imports` | `std.collections.map.Map[u32, u32]` | the import code of every set an id imports, by the id |
| `names` | `std.collections.map.Map[str, u32]` | the id of every name the source spelled, each name owned |
| `named` | `std.collections.map.Map[u32, bool]` | the ids names took |
| `spelled` | `std.collections.map.Map[u32, bool]` | the ids the text's numbers spell, every statement's seen ahead and every one read |
| `next` | `u32` | the lowest id a name may take next, every id below it spelled or taken |
| `top` | `u32` | the highest id the stream has seen |
| `linkage` | `bool` | whether an OpCapability declared Linkage, which makes the module an object a link takes |

## Functions

### float_format

```mach
pub fun float_format(bits: u32, encoding: *masc.core.operand.Value) opt[masc.syntax.float.Encoding]
```

the encoding the literals of a float type of `bits` round to, as its OpTypeFloat's FPEncoding operand `encoding`
states it, none for an encoding or a width masc rounds to none: binary16, binary32 and binary64 are a float type of
no encoding, BFloat16KHR is bfloat16 and Float8E4M3EXT and Float8E5M2EXT ocp float8's e4m3 and e5m2

### scalar

```mach
pub fun scalar(p: ptr, id: u32) opt[Scalar]
```

the scalar type `id` is, or the scalar type of the value `id` names, none for neither

### width

```mach
pub fun width(p: ptr, id: u32) opt[u8]
```

the bytes of whole words a literal of the scalar type `id` is, or of the type of the value it names, none for an id
of no scalar type or one wider than a literal holds

### space

```mach
pub fun space(p: ptr, at: u16, index: u32) opt[u32]
```

the import code of the set id `index` imports, in the imports space, or the type of id `index` in the id space

### numbered

```mach
pub fun numbered(p: ptr, n: u32) res[u32, str]
```

the id the source's `%` and number `n` spells, refused where a name took it or it is 0

### named

```mach
pub fun named(p: ptr, name: View) res[u32, str]
```

the id the source's `%` and `name` spells, at its first sight the lowest id no number spells and no name took

