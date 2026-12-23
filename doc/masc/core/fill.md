[masc](../README.md) / [core](README.md) / **fill**

# masc.core.fill

the code fill of an instruction set: the no-op patterns that pad code to an alignment, and the order they fill a gap in

Source: [`src/core/fill.mach`](../../../src/core/fill.mach)

Uses types from [`masc.core.requirement`](requirement.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pattern`](#pattern) | `rec` | bytes that pad code to an alignment |
| [`Order`](#order) | `def` | the order a gap is filled in |
| [`Fill`](#fill) | `rec` | a set's code fill |

| Functions | |
| :--- | :--- |
| [`next`](#next) | the pattern a gap of `left` bytes is filled with next under the context `ctx`, nil when none fits |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LONGEST_FIRST` | `Order` | `0` |  |
| `REMAINDER_FIRST` | `Order` | `1` |  |
| `ZERO_BYTE` | `Pattern` | `Pattern{...}` | the zero byte that pads a gap below a fill's unit |

## Types

### Pattern

```mach
pub rec Pattern {
    bytes:    *u8;
    len:      u32;
    requires: masc.core.requirement.Requirement;
}
```

bytes that pad code to an alignment

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `*u8` | the encoded instruction |
| `len` | `u32` | how many bytes it is |
| `requires` | `masc.core.requirement.Requirement` | what the context must hold to admit it, as risc-v c.nop needs c |

### Order

```mach
pub def Order: u8
```

the order a gap is filled in

| Field | Type | |
| :--- | :--- | :--- |
| `LONGEST_FIRST` |  | the longest admitted pattern that fits, in turn |
| `REMAINDER_FIRST` |  | the part of the gap the longest admitted pattern does not divide is written first, by the longest patterns that fit it whether or not the context admits them, since only data leaves code off the admitted patterns, and the longest admitted patterns fill the rest |

### Fill

```mach
pub rec Fill {
    patterns: *Pattern;
    count:    u32;
    order:    Order;
    unit:     u32;
}
```

a set's code fill

| Field | Type | |
| :--- | :--- | :--- |
| `patterns` | `*Pattern` | its no-op patterns, longest first |
| `count` | `u32` | how many there are |
| `order` | `Order` | the order they fill a gap in |
| `unit` | `u32` | the alignment every instruction of the set keeps whatever the selection: the part of a gap it does not divide is zero bytes, written first, since only data leaves code off it |

## Functions

### next

```mach
pub fun next(f: *Fill, ctx: *masc.core.state.Context, left: u64) *Pattern
```

the pattern a gap of `left` bytes is filled with next under the context `ctx`, nil when none fits. the one place the
order is read, so a builder and a disassembler agree on what a fill is

