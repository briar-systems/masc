[masc](../README.md) / [core](README.md) / **state**

# masc.core.state

execution state: the axes code runs under, and the context every reader takes

an extension is something the processor implements, a state is something
code runs under and may switch between, as x86's code width, risc-v's xlen
or aarch64's streaming mode, and an assembler mode (`masc.core.mode`) is
only how source is read. a set declares its state as axes, each with its
values and the one it starts at, and whether code may switch it.

a requirement is stated over atoms (`masc.core.requirement`): an atom below
the catalog's row count is an extension, and the atoms after it are the
state values, axis by axis, so `xlen=64` is one atom as `zba` is. a context
is a closed selection, a value for every axis and the view of the register
file they make, and `admits` is the one predicate: every row, register,
pattern, bound and binding is admitted through it. a reader takes the
context of the statement it reads or writes, which may be wider or narrower
than the object's.

a selection's spelling may state values of the axes, as risc-v's `rv64`
states xlen=64, which a context takes over the architecture's initial ones.

what a context leaves unmet of a requirement, and its wording, is
`masc.core.unmet`'s.

Source: [`src/core/state.mach`](../../../src/core/state.mach)

Uses types from [`masc.core.extension`](extension.md), [`masc.core.quantity`](quantity.md), [`masc.core.register`](register.md), [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Value`](#value) | `rec` | one value of an axis |
| [`Values`](#values) | `rec` | values as a pointer to static rows and a count |
| [`Axis`](#axis) | `rec` | one axis of a set's execution state |
| [`Axes`](#axes) | `rec` | a set's axes as a pointer to static rows and a count, at most MAX_AXES |
| [`Settings`](#settings) | `rec` | the value of every axis, by axis, each an index of its axis's values |
| [`Placed`](#placed) | `rec` | a state value by its axis and its index among the axis's values |
| [`Context`](#context) | `rec` | what a reader reads or writes under: the selection, the value of every axis and the view of the register file they make, and the state of the stream it is in |
| [`Error`](#error) | `tag` | why a context or its view of a register file was not made |

| Functions | |
| :--- | :--- |
| [`atom_count`](#atom_count) | how many atoms the catalog and the axes number: the extensions, then every value of every axis |
| [`atom`](#atom) | the atom of value `value` of axis `axis` |
| [`place`](#place) | the axis and value of atom `id`, none for an extension or an atom past every axis |
| [`lookup`](#lookup) | the atom `text[at..at + len]` names: an extension by its name in the catalog, or a state value as its axis, `=` and its value, as `xlen=64`, the spelling `masc.core.unmet.spell_atom` writes |
| [`initial`](#initial) | every axis of `axes` at its initial value |
| [`make`](#make) | a context of `selection` under `axes`, each axis at its value of `start` unless the selection's spelling states another |
| [`holds`](#holds) | whether the context holds atom `id`: its selection holds the extension, or its axis is at the value |
| [`meets`](#meets) | whether the context meets the alternative `alt`: every atom of its `all` held and none of its `none` |
| [`admits`](#admits) | whether the context meets any alternative of `required`, or `required` has none |
| [`set`](#set) | the context with axis `axis` at value `value` |
| [`select`](#select) | the view of `file` through the context: the rows it admits, of a number its class has under it, the quantity each slot binds, and the range of multipliers every bound of a quantity that holds leaves |
| [`gauge`](#gauge) | the gauge of `q` that measures it under the context, none when no gauge of it holds, as a quantity nothing reads at run time or aarch64's svl outside streaming mode |
| [`column`](#column) | the column of `file` for `format` the context reads: the first of the format whose flavour it holds, none when the file has none it holds |
| [`debug_number`](#debug_number) | the number `format` gives `reg` under the context, by the column whose flavour it holds, as 32-bit x86 code numbers esp 4 where 64-bit code numbers rsp 7 |
| [`from_debug_number`](#from_debug_number) | the register `format` gives the number `number` under the context, none when the file has no such column or no register has the number |
| [`init`](#init) | a context of `selection` under `axes` at `start` with its view of `file` made into `view`, which the caller keeps for as long as the context, as `select` makes it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_AXES` | `u32` | `8` | the most axes a set declares, so a context holds the value of every axis without storage of its own |
| `NO_AXES` | `Axes` | `Axes{...}` | the axes of a set whose code runs under no state, as spir-v and wasm |

## Types

### Value

```mach
pub rec Value {
    name: str;
    flag: str;
    doc:  str;
}
```

one value of an axis

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its spelling, as `64` of xlen or `on` of streaming, which a requirement's wording writes after the axis |
| `flag` | `str` | the command line flag that starts code at it, nil for none |
| `doc` | `str` | one line for the flag's help |

### Values

```mach
pub rec Values {
    at:  *Value;
    len: u32;
}
```

values as a pointer to static rows and a count

### Axis

```mach
pub rec Axis {
    name:       str;
    values:     Values;
    initial:    u8;
    switchable: bool;
    held:       str;
    roles:      bool;
    gates:      bool;
}
```

one axis of a set's execution state

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, as `xlen` |
| `values` | `Values` | the values it takes, at least two |
| `initial` | `u8` | the value code runs under when nothing states one, an index of `values` |
| `switchable` | `bool` | whether code switches it within an object, as x86's `.code32` does its width. one that is not is fixed by the architecture and the selection for the whole object, as risc-v's xlen |
| `held` | `str` | the register of the set's file the value is held in, which code changes it by writing, as aarch64's fpcr holding nep, nil where no register of the file holds it, as x86's width |
| `roles` | `bool` | whether it decides only how an instruction uses its operands, as aarch64's nep, and never which rows, registers or spellings are admitted or how bytes decode, so text read under any of its values reads alike and states it by no directive |
| `gates` | `bool` | whether it decides only which rows are admitted and never what an encoding means, as aarch64's streaming mode, so bytes that decode under no value in force may be read under another, which the text states by the axis's directive. false for one that changes a decoding, as x86's width |

### Axes

```mach
pub rec Axes {
    at:  *Axis;
    len: u32;
}
```

a set's axes as a pointer to static rows and a count, at most MAX_AXES

### Settings

```mach
pub rec Settings {
    at: [MAX_AXES]u8;
}
```

the value of every axis, by axis, each an index of its axis's values

### Placed

```mach
pub rec Placed {
    axis:  u32;
    value: u8;
}
```

a state value by its axis and its index among the axis's values

### Context

```mach
pub rec Context {
    selection: *masc.core.extension.Selection;
    axes:      *Axes;
    values:    Settings;
    view:      *masc.core.register.Available;
    stream:    ptr;
}
```

what a reader reads or writes under: the selection, the value of every axis and the view of the register file they
make, and the state of the stream it is in

| Field | Type | |
| :--- | :--- | :--- |
| `selection` | `*masc.core.extension.Selection` | the closed selection |
| `axes` | `*Axes` | the set's axes, which number the state atoms after the selection's catalog |
| `values` | `Settings` | the value of each axis, in the order of `axes` |
| `view` | `*masc.core.register.Available` | the register file viewed through the selection and the values, nil while it is being made |
| `stream` | `ptr` | the state a typed stream keeps across instructions, nil for a set with none |

### Error

```mach
pub tag Error: u8 {
    unknown: masc.core.requirement.Id;
    twice:   u32;
    empty:   u8;
    memory:  std.allocator.Error;
}
```

why a context or its view of a register file was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` | `masc.core.requirement.Id` | the selection states an atom past its catalog that is no value of the set's axes |
| `twice` | `u32` | the selection states two values of the axis of this index |
| `empty` | `u8` | the bounds that hold leave this quantity no multiplier, as a selection whose extensions state two vector lengths |
| `memory` | `std.allocator.Error` | the allocator refused the view's storage |

## Functions

### atom_count

```mach
pub fun atom_count(catalog: *masc.core.extension.Catalog, axes: *Axes) u32
```

how many atoms the catalog and the axes number: the extensions, then every value of every axis

### atom

```mach
pub fun atom(catalog: *masc.core.extension.Catalog, axes: *Axes, axis: u32, value: u8) masc.core.requirement.Id
```

the atom of value `value` of axis `axis`

### place

```mach
pub fun place(catalog: *masc.core.extension.Catalog, axes: *Axes, id: masc.core.requirement.Id) opt[Placed]
```

the axis and value of atom `id`, none for an extension or an atom past every axis

### lookup

```mach
pub fun lookup(catalog: *masc.core.extension.Catalog, axes: *Axes, text: str, at: usize, len: usize) opt[masc.core.requirement.Id]
```

the atom `text[at..at + len]` names: an extension by its name in the catalog, or a state value as its axis, `=` and
its value, as `xlen=64`, the spelling `masc.core.unmet.spell_atom` writes. none when it names neither

### initial

```mach
pub fun initial(axes: *Axes) Settings
```

every axis of `axes` at its initial value

### make

```mach
pub fun make(selection: *masc.core.extension.Selection, axes: *Axes, start: Settings) res[Context, Error]
```

a context of `selection` under `axes`, each axis at its value of `start` unless the selection's spelling states
another. its view is nil until `select` makes one

| Parameter | |
| :--- | :--- |
| **returns** | the context, or the first atom the selection states that names no value or a second value of one axis |

### holds

```mach
pub fun holds(ctx: *Context, id: masc.core.requirement.Id) bool
```

whether the context holds atom `id`: its selection holds the extension, or its axis is at the value

### meets

```mach
pub fun meets(ctx: *Context, alt: masc.core.requirement.Alternative) bool
```

whether the context meets the alternative `alt`: every atom of its `all` held and none of its `none`

### admits

```mach
pub fun admits(ctx: *Context, required: masc.core.requirement.Requirement) bool
```

whether the context meets any alternative of `required`, or `required` has none. the one admission predicate:
every row, register, pattern, bound and binding is admitted by it

### set

```mach
pub fun set(ctx: *Context, axis: u32, value: u8) bool
```

the context with axis `axis` at value `value`

| Parameter | |
| :--- | :--- |
| **returns** | whether the set has the axis and the axis the value, the context unchanged when not |

### select

```mach
pub fun select(a: *std.allocator.Allocator, file: *masc.core.register.File, ctx: *Context) res[masc.core.register.Available, Error]
```

the view of `file` through the context: the rows it admits, of a number its class has under it, the quantity each
slot binds, and the range of multipliers every bound of a quantity that holds leaves. the context and the file must
outlive it, and the caller sets it as the context's view

| Parameter | |
| :--- | :--- |
| **returns** | the view, or why it was not made: a quantity whose bounds leave no multiplier of its domain, or the allocator's refusal of the view's storage |

### gauge

```mach
pub fun gauge(ctx: *Context, q: *masc.core.quantity.Quantity) opt[*masc.core.quantity.Gauge]
```

the gauge of `q` that measures it under the context, none when no gauge of it holds, as a quantity nothing reads at run
time or aarch64's svl outside streaming mode. its gauges are exclusive, so the first that holds is the one

### column

```mach
pub fun column(file: *masc.core.register.File, format: masc.core.register.Format, ctx: *Context) opt[*masc.core.register.Column]
```

the column of `file` for `format` the context reads: the first of the format whose flavour it holds, none when the
file has none it holds

### debug_number

```mach
pub fun debug_number(file: *masc.core.register.File, reg: masc.core.register.Id, format: masc.core.register.Format, ctx: *Context) opt[u32]
```

the number `format` gives `reg` under the context, by the column whose flavour it holds, as 32-bit x86 code numbers
esp 4 where 64-bit code numbers rsp 7. none when the file has no such column or the format leaves it unnumbered

### from_debug_number

```mach
pub fun from_debug_number(file: *masc.core.register.File, number: u32, format: masc.core.register.Format, ctx: *Context) opt[masc.core.register.Id]
```

the register `format` gives the number `number` under the context, none when the file has no such column or no
register has the number

### init

```mach
pub fun init(a: *std.allocator.Allocator, file: *masc.core.register.File, selection: *masc.core.extension.Selection, axes: *Axes, start: Settings, view: *masc.core.register.Available) res[Context, Error]
```

a context of `selection` under `axes` at `start` with its view of `file` made into `view`, which the caller keeps for
as long as the context, as `select` makes it

| Parameter | |
| :--- | :--- |
| **returns** | the context, or why it or its view was not made |

