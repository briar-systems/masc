[masc](../README.md) / [core](README.md) / **layout**

# masc.core.layout

where an operand's bits lie in a fixed-width unit, the facts a set states once per operand layout

most fields of a fixed-width set are slices of an operand's encoded number: a
split immediate is pieces of one number, a register is a run of bits holding
its number less a range's first, and an enumerant is bits holding a member's
value. a layout, choice or position states those pieces and the operand shape
once. the records are every fixed-width set's, as risc-v's and aarch64's

Source: [`src/core/layout.mach`](../../../src/core/layout.mach)

Uses types from [`masc.core.operand`](operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Piece`](#piece) | `rec` | `len` bits of the encoded number from bit `lo` land at bit `at` of the unit |
| [`Pieces`](#pieces) | `rec` | pieces as a pointer to static pieces and a count |
| [`Layout`](#layout) | `rec` | an immediate operand and where its bits lie |
| [`Choice`](#choice) | `rec` | an enumerant or condition operand and where its bits lie |
| [`Position`](#position) | `rec` | a register operand's position, its range and where its number lies |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_PIECES` | `Pieces` | `Pieces{...}` |  |

## Types

### Piece

```mach
pub rec Piece {
    lo:  u8;
    len: u8;
    at:  u8;
}
```

`len` bits of the encoded number from bit `lo` land at bit `at` of the unit

### Pieces

```mach
pub rec Pieces {
    at:  *Piece;
    len: u32;
}
```

pieces as a pointer to static pieces and a count

### Layout

```mach
pub rec Layout {
    name:   str;
    unit:   u8;
    pieces: Pieces;
    value:  masc.core.operand.Immediate;
}
```

an immediate operand and where its bits lie

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name diagnostics and generators spell |
| `unit` | `u8` | the bits of the unit it lies in |
| `pieces` | `Pieces` | where the encoded number lands |
| `value` | `masc.core.operand.Immediate` | the operand shape |

### Choice

```mach
pub rec Choice {
    name:   str;
    unit:   u8;
    pieces: Pieces;
    values: masc.core.operand.Enumeration;
}
```

an enumerant or condition operand and where its bits lie

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name diagnostics and generators spell |
| `unit` | `u8` | the bits of the unit it lies in |
| `pieces` | `Pieces` | where the member's value lands |
| `values` | `masc.core.operand.Enumeration` | the members |

### Position

```mach
pub rec Position {
    name:     str;
    unit:     u8;
    first:    u32;
    count:    u32;
    at:       u8;
    len:      u8;
    excluded: masc.core.operand.Numbers;
    group:    u8;
}
```

a register operand's position, its range and where its number lies

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name diagnostics and generators spell |
| `unit` | `u8` | the bits of the unit it lies in |
| `first` | `u32` | the lowest register number it admits |
| `count` | `u32` | how many numbers it admits from first, 0 for every number |
| `at` | `u8` | the bit of the unit the number starts at |
| `len` | `u8` | how many bits the number takes |
| `excluded` | `masc.core.operand.Numbers` | the numbers it never admits |
| `group` | `u8` | the registers its number names together, as a power of two exponent, 0 for one, as an even pair's 1. the excluded numbers are the ones off the group's alignment |

