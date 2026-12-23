[masc](../README.md) / [core](README.md) / **quantity**

# masc.core.quantity

a quantity that scales with the implementation, the selection or the state code runs under, as the vector length or
risc-v's xlen

a quantity is a unit of bits times a multiplier, the multiplier one of its
domain: the powers of two in a range, as a vector length, or every step of
a range, as sparc's window count. its bounds narrow the multiplier where
their requirement holds, as zvl128b states vlen is at least 128 bits or rv64
states xlen is 64, and the multiplier a context resolves is the range every
bound that holds leaves, refused when that is empty. a range of one value is
the quantity fixed, and a wider one is the implementation's choice within it.

a register width or footprint names a slot, not a quantity: the slot binds a
quantity under a requirement, as aarch64's z registers are vl wide outside
streaming mode and svl wide in it, so one file serves both and a context
reads the quantity its state binds. a scaled amount is a fixed part plus a
part per unit of its slot's multiplier.

Source: [`src/core/quantity.mach`](../../../src/core/quantity.mach)

Uses types from [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Range`](#range) | `rec` | a range of multipliers, least to most, both included |
| [`Steps`](#steps) | `rec` | every step-th multiplier from least to most |
| [`Domain`](#domain) | `tag` | the multipliers a quantity may take |
| [`Bound`](#bound) | `rec` | a narrowing of a quantity's multiplier while a requirement holds |
| [`Bounds`](#bounds) | `rec` | bounds as a pointer to static rows and a count |
| [`Gauge`](#gauge) | `rec` | a register row whose value counts a quantity while a requirement holds, which reads multiplier * unit / count |
| [`Gauges`](#gauges) | `rec` | the gauges of a quantity as a pointer to static rows and a count |
| [`Quantity`](#quantity) | `rec` | one quantity of a register file |
| [`Quantities`](#quantities) | `rec` | quantities as a pointer to static rows and a count |
| [`Binding`](#binding) | `rec` | a slot bound to a quantity while a requirement holds |
| [`Bindings`](#bindings) | `rec` | bindings as a pointer to static rows and a count |
| [`Scaled`](#scaled) | `rec` | an amount of the fixed part plus per times the multiplier of the quantity one slot binds |

| Functions | |
| :--- | :--- |
| [`at`](#at) | the amount of `q` at multiplier `m` of its slot's quantity |
| [`same`](#same) | whether amounts `a` and `b` are one at every multiplier, the slot of each read only where it has a per part |
| [`reads`](#reads) | the count gauge `g` of `q` reads at multiplier `m` |
| [`multiplier`](#multiplier) | the multiplier of `q` a read of `value` from the register of its gauge `g` stands for, none when the value is no multiplier of its domain |
| [`share`](#share) | what a scaled amount's `per` per multiplier of `q` comes to per count the register of its gauge `g` reads, in any unit and of either sign, as a save slot below the canonical frame address |
| [`span`](#span) | the range a domain spans, least to most |
| [`legal`](#legal) | whether `m` is a multiplier of the domain |
| [`next`](#next) | the least multiplier of the domain past `m`, none when none is |
| [`clip`](#clip) | `r` narrowed to the multipliers `b` admits, an empty range when they share none |
| [`meets`](#meets) | whether the range holds a multiplier of the domain |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_BOUNDS` | `Bounds` | `Bounds{...}` |  |
| `NO_GAUGES` | `Gauges` | `Gauges{...}` |  |
| `NO_QUANTITIES` | `Quantities` | `Quantities{...}` |  |
| `NO_BINDINGS` | `Bindings` | `Bindings{...}` |  |
| `UNBOUND` | `u8` | `0xFF` | the quantity index a slot binds when no binding holds |

## Types

### Range

```mach
pub rec Range {
    least: u32;
    most:  u32;
}
```

a range of multipliers, least to most, both included

### Steps

```mach
pub rec Steps {
    least: u32;
    most:  u32;
    step:  u32;
}
```

every step-th multiplier from least to most

| Field | Type | |
| :--- | :--- | :--- |
| `least` | `u32` | the first |
| `most` | `u32` | the last that may be reached |
| `step` | `u32` | the distance between two, at least 1 |

### Domain

```mach
pub tag Domain: u8 {
    powers: Range;
    range:  Steps;
}
```

the multipliers a quantity may take

| Case | Payload | |
| :--- | :--- | :--- |
| `powers` | `Range` | the powers of two within the range, as a vector length |
| `range` | `Steps` | every step of the range, as sparc's 2 to 32 register windows |

### Bound

```mach
pub rec Bound {
    when:  masc.core.requirement.Requirement;
    least: u32;
    most:  u32;
}
```

a narrowing of a quantity's multiplier while a requirement holds

| Field | Type | |
| :--- | :--- | :--- |
| `when` | `masc.core.requirement.Requirement` | the requirement, over extensions and state values |
| `least` | `u32` | the least multiplier it admits |
| `most` | `u32` | the most |

### Bounds

```mach
pub rec Bounds {
    at:  *Bound;
    len: u32;
}
```

bounds as a pointer to static rows and a count

### Gauge

```mach
pub rec Gauge {
    row:   u32;
    count: u32;
    when:  masc.core.requirement.Requirement;
}
```

a register row whose value counts a quantity while a requirement holds, which reads multiplier * unit / count

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row of the quantity's own file, as risc-v's vlenb or aarch64's vg |
| `count` | `u32` | the bits of the quantity one count of the value stands for, whole at every multiplier of the domain: 8 for vlenb, which reads vlen in bytes, 64 for vg, which reads vl in 8-byte granules, and 32 for a register counting the 32-bit elements of the quantity |
| `when` | `masc.core.requirement.Requirement` | the requirement, over extensions and state values, under which the row measures the quantity, the empty requirement for every state, as aarch64's vg reads vl under streaming=off and svl under streaming=on |

### Gauges

```mach
pub rec Gauges {
    at:  *Gauge;
    len: u32;
}
```

the gauges of a quantity as a pointer to static rows and a count. they are exclusive, so at most one holds under a
state, and each may name its own row, as a set whose length registers are banked by mode. none measures a quantity
nothing reads at run time, as risc-v's xlen, which only the selection fixes, and `masc.core.state.gauge` resolves the
one a state reads

### Quantity

```mach
pub rec Quantity {
    name:   str;
    unit:   u32;
    domain: Domain;
    bounds: Bounds;
    gauges: Gauges;
}
```

one quantity of a register file

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the spelling diagnostics use, as `vlen` |
| `unit` | `u32` | the bits it holds at multiplier 1 |
| `domain` | `Domain` | the multipliers it may take |
| `bounds` | `Bounds` | what narrows the multiplier, under which requirement |
| `gauges` | `Gauges` | what reads it at run time under each state, so a consumer scales by the register's value through the row alone |

### Quantities

```mach
pub rec Quantities {
    at:  *Quantity;
    len: u32;
}
```

quantities as a pointer to static rows and a count

### Binding

```mach
pub rec Binding {
    slot:     u8;
    when:     masc.core.requirement.Requirement;
    quantity: u8;
}
```

a slot bound to a quantity while a requirement holds. a slot's bindings are exclusive, so at most one holds

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u8` | the slot a scaled amount names |
| `when` | `masc.core.requirement.Requirement` | the requirement under which it binds |
| `quantity` | `u8` | the index of the quantity it binds in its file |

### Bindings

```mach
pub rec Bindings {
    at:  *Binding;
    len: u32;
}
```

bindings as a pointer to static rows and a count

### Scaled

```mach
pub rec Scaled {
    fixed: u32;
    per:   u32;
    scale: u8;
}
```

an amount of the fixed part plus per times the multiplier of the quantity one slot binds

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `u32` | the part no quantity changes |
| `per` | `u32` | the part added for each unit of the multiplier |
| `scale` | `u8` | the slot whose quantity's multiplier it scales with, read only when per is nonzero, and one slot for every part of a register and its class |

## Functions

### at

```mach
pub fun at(q: Scaled, m: u64) u64
```

the amount of `q` at multiplier `m` of its slot's quantity

### same

```mach
pub fun same(a: Scaled, b: Scaled) bool
```

whether amounts `a` and `b` are one at every multiplier, the slot of each read only where it has a per part

### reads

```mach
pub fun reads(q: *Quantity, g: *Gauge, m: u64) u64
```

the count gauge `g` of `q` reads at multiplier `m`

### multiplier

```mach
pub fun multiplier(q: *Quantity, g: *Gauge, value: u64) opt[u64]
```

the multiplier of `q` a read of `value` from the register of its gauge `g` stands for, none when the value is no
multiplier of its domain

### share

```mach
pub fun share(q: *Quantity, g: *Gauge, per: i64) opt[i64]
```

what a scaled amount's `per` per multiplier of `q` comes to per count the register of its gauge `g` reads, in any
unit and of either sign, as a save slot below the canonical frame address. none when the share is no whole unit

### span

```mach
pub fun span(d: Domain) Range
```

the range a domain spans, least to most

### legal

```mach
pub fun legal(d: Domain, m: u64) bool
```

whether `m` is a multiplier of the domain

### next

```mach
pub fun next(d: Domain, m: u64) opt[u64]
```

the least multiplier of the domain past `m`, none when none is. 0 starts at the first

### clip

```mach
pub fun clip(r: Range, b: *Bound) Range
```

`r` narrowed to the multipliers `b` admits, an empty range when they share none

### meets

```mach
pub fun meets(d: Domain, r: Range) bool
```

whether the range holds a multiplier of the domain

