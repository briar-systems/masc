[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **valtype**

# masc.isa.wasm.valtype

masc's codes of wasm value types, as its stream holds them and as mink's wasm facts state them

masc names a value type by one code: a number or vector type by its byte, a nullable reference to an abstract heap
type by its one-byte shorthand, and any other reference type by its low byte `ref` or `ref null` with its heap type
above it, an abstract one less 0x80 and a type index as itself. the stream keeps the low 32 bits of the code, which
hold every type whose heap type's index is below 2^23. mink's facts state a value type as a typed `fact.Value`, a
heap type's index as the type entry of the object that index names, which is the entry of that position, as an
object's types are its first entries.

Source: [`src/isa/wasm/valtype.mach`](../../../../src/isa/wasm/valtype.mach)

| Functions | |
| :--- | :--- |
| [`widened`](#widened) | the stream's code of a value type, the low 32 bits of masc's code, widened back to it |
| [`stream_code`](#stream_code) | the stream's code of the value type of masc's code `code` |
| [`held_by_stream`](#held_by_stream) | whether the stream's code holds the value type of masc's code `code` whole, as it does a heap type's index below 2^23 |
| [`value`](#value) | the value type masc's code `code` names, as mink's facts state it |
| [`reference`](#reference) | the reference type masc's code `code` names, as mink's facts state it |
| [`code_of`](#code_of) | masc's code of the value type `v`, as `value` reads it back |
| [`reference_code`](#reference_code) | masc's code of the reference type `r`, as `reference` reads it back: a nullable reference to an abstract heap type by its shorthand, as mink's facts write it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FUNCREF` | `u8` | `0x70` | the byte of funcref, the element kind a segment of function indices writes as 0 |

## Functions

### widened

```mach
pub fun widened(code: u32) i64
```

the stream's code of a value type, the low 32 bits of masc's code, widened back to it

### stream_code

```mach
pub fun stream_code(code: i64) u32
```

the stream's code of the value type of masc's code `code`

### held_by_stream

```mach
pub fun held_by_stream(code: i64) bool
```

whether the stream's code holds the value type of masc's code `code` whole, as it does a heap type's index below 2^23

### value

```mach
pub fun value(code: i64) mink.format.wasm.fact.Value
```

the value type masc's code `code` names, as mink's facts state it

### reference

```mach
pub fun reference(code: i64) mink.format.wasm.fact.Reference
```

the reference type masc's code `code` names, as mink's facts state it

### code_of

```mach
pub fun code_of(v: *mink.format.wasm.fact.Value) i64
```

masc's code of the value type `v`, as `value` reads it back

### reference_code

```mach
pub fun reference_code(r: *mink.format.wasm.fact.Reference) i64
```

masc's code of the reference type `r`, as `reference` reads it back: a nullable reference to an abstract heap type
by its shorthand, as mink's facts write it

