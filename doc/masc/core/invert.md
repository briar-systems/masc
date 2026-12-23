[masc](../README.md) / [core](README.md) / **invert**

# masc.core.invert

the inverse of each conditional branch row of an instruction set

a conditional branch's inverse jumps exactly where it does not, to the same
target. it is a fact of the set of its own, which a relaxation reads as the
first step of an out-of-range branch's longer form and a compiler's block
layout reads to turn `bcc next; b other` into `b!cc other`. the inverse is a
row and, for each of its operands, where its value comes from: the same
operand of the branch, the branch's condition with bits flipped, or an
immediate of the branch plus a constant. x86 states its condition in the
opcode, so jne is je's inverse row, each operand the same. aarch64's b.cond
is its own inverse row with the condition's low bit flipped, al and nv
always, so a b.cond on either has none. cbgt x0, x1's inverse is cbge x1, x0,
and cbgt x0, #1's is cblt x0, #2, so cbgt x0, #63's is none. a row with no
inverse, as x86's jcxz and loop, is absent from the table.

Source: [`src/core/invert.mach`](../../../src/core/invert.mach)

Uses types from [`masc.core.dispatch`](dispatch.md), [`masc.core.index`](index.md), [`masc.core.inst`](inst.md), [`masc.core.operand`](operand.md), [`masc.core.row`](row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Flip`](#flip) | `rec` | an enumerant or condition operand's value with `mask` flipped, as an inverted branch condition |
| [`Shift`](#shift) | `rec` | an immediate operand's value plus a constant, as the inverse of aarch64's `cbgt x0, #1` is `cblt x0, #2` |
| [`Source`](#source) | `tag` | where one operand of the inverse takes its value from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count |
| [`Inversion`](#inversion) | `rec` | the inverse of one conditional branch row |
| [`Inversions`](#inversions) | `rec` | inversions as a pointer to static inversions and a count, with the index that finds one by the key of its row |
| [`Inverse`](#inverse) | `rec` | the inverse of an instruction |

| Functions | |
| :--- | :--- |
| [`find`](#find) | the inversion of row `r`, found by the row's key through the inversions' index, none for a row with no inverse |
| [`flipped`](#flipped) | condition or enumerant value `n` with the bits of `f`'s mask flipped, none for a value whose flip is no inverse |
| [`shifted`](#shifted) | immediate `n` plus `s`'s constant, none for a sum operand `desc` of the inverse does not admit |
| [`flip_value`](#flip_value) | `v` with the bits of `f`'s mask flipped, none for a value with no bits to flip, as an enumerant whose params its bits name, or one whose flip is no inverse |
| [`shift_value`](#shift_value) | `v` plus `s`'s constant as operand `desc` of the inverse, none for a value that is no immediate or a sum it does not admit |
| [`inverse`](#inverse-1) | the inverse of branch `ins` under the set's inversions `all` into `out` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SOURCES` | `Sources` | `Sources{...}` |  |
| `NO_INVERSIONS` | `Inversions` | `Inversions{...}` | the inversions of a set with none |

## Types

### Flip

```mach
pub rec Flip {
    operand: u8;
    mask:    u32;
    fixed:   u32;
}
```

an enumerant or condition operand's value with `mask` flipped, as an inverted branch condition

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand of the branch |
| `mask` | `u32` | the bits flipped |
| `fixed` | `u32` | the values below 32 whose flip is no inverse, a bit each, as aarch64's al and nv are both always, so a branch holding one has no inverse |

### Shift

```mach
pub rec Shift {
    operand: u8;
    by:      i64;
}
```

an immediate operand's value plus a constant, as the inverse of aarch64's `cbgt x0, #1` is `cblt x0, #2`

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand of the branch |
| `by` | `i64` | what is added to its value. a sum the inverse's operand does not admit, as cbgt's #63, leaves the branch no inverse |

### Source

```mach
pub tag Source: u8 {
    operand: u8;
    flipped: Flip;
    shifted: Shift;
}
```

where one operand of the inverse takes its value from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the value of this operand of the branch, its target among them |
| `flipped` | `Flip` | an operand of the branch with bits flipped |
| `shifted` | `Shift` | an immediate operand of the branch plus a constant |

### Sources

```mach
pub rec Sources {
    at:  *Source;
    len: u32;
}
```

sources as a pointer to static sources and a count

### Inversion

```mach
pub rec Inversion {
    row:     u32;
    inverse: u32;
    values:  Sources;
}
```

the inverse of one conditional branch row

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the branch, by its index in the set's rows |
| `inverse` | `u32` | its inverse, by its index in the set's rows |
| `values` | `Sources` | where each operand of the inverse takes its value from, one per operand of the inverse |

### Inversions

```mach
pub rec Inversions {
    at:   *Inversion;
    len:  u32;
    keys: masc.core.index.Index;
}
```

inversions as a pointer to static inversions and a count, with the index that finds one by the key of its row

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `masc.core.index.Index` | one entry per inversion, under the key of its branch row, whose row is the inversion's place in `at` |

### Inverse

```mach
pub rec Inverse {
    row:    *masc.core.row.Row;
    values: [operand.MAX_OPERANDS]masc.core.operand.Value;
}
```

the inverse of an instruction

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row it encodes |
| `values` | `[operand.MAX_OPERANDS]masc.core.operand.Value` | its operand values, one per operand of the row, its target the branch's |

## Functions

### find

```mach
pub fun find(all: Inversions, r: *masc.core.row.Row) opt[*Inversion]
```

the inversion of row `r`, found by the row's key through the inversions' index, none for a row with no inverse

### flipped

```mach
pub fun flipped(n: u32, f: Flip) opt[u32]
```

condition or enumerant value `n` with the bits of `f`'s mask flipped, none for a value whose flip is no inverse

### shifted

```mach
pub fun shifted(desc: *masc.core.operand.Operand, n: i64, s: Shift) opt[i64]
```

immediate `n` plus `s`'s constant, none for a sum operand `desc` of the inverse does not admit

### flip_value

```mach
pub fun flip_value(v: *masc.core.operand.Value, f: Flip) masc.core.operand.Value
```

`v` with the bits of `f`'s mask flipped, none for a value with no bits to flip, as an enumerant whose params its bits
name, or one whose flip is no inverse

### shift_value

```mach
pub fun shift_value(desc: *masc.core.operand.Operand, v: *masc.core.operand.Value, s: Shift) masc.core.operand.Value
```

`v` plus `s`'s constant as operand `desc` of the inverse, none for a value that is no immediate or a sum it does not
admit

### inverse

```mach
pub fun inverse(codec: *masc.core.dispatch.Codec, all: Inversions, ins: *masc.core.inst.Inst, out: *Inverse) bool
```

the inverse of branch `ins` under the set's inversions `all` into `out`

| Parameter | |
| :--- | :--- |
| `codec` | the set's codec, whose rows the inversions index |
| **returns** | whether `ins`'s row has an inverse and every operand of the inverse took a value, false for a row with no inverse, a condition whose flip is no inverse or a shifted immediate the inverse does not admit |

