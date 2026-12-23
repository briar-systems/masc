[masc](../README.md) / [core](README.md) / **mode**

# masc.core.mode

assembler modes: how a set reads its source, apart from what it selects

a mode is a setting the source is read under that is no fact of the
object and no member of the selection, as risc-v's pic, rvc and relax,
x86's code width or arm's instruction set. a set declares each as a row:
its name, its values and the one it starts at, and a mode of two values
may be a switch the command line turns on with `--x` and off with
`--no-x`. the builder holds the value of every
mode of its set, which the caller's flags set before the first statement
and a directive changes between statements, and a spelling or a row
that holds only under some values names them as settings. a mode and a
value are their rows, never their names or their places, so a spelling
reads a mode by `holds` alone.

Source: [`src/core/mode.mach`](../../../src/core/mode.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Value`](#value) | `rec` | one value of a mode |
| [`Values`](#values) | `rec` | values as a pointer to rows and a count |
| [`Switch`](#switch) | `rec` | a mode the command line turns on with `--flag` and off with `--no-flag` |
| [`Mode`](#mode) | `rec` | one mode of a set |
| [`Modes`](#modes) | `rec` | a set's modes as a pointer to rows and a count, at most MAX_MODES |
| [`Setting`](#setting) | `rec` | a mode at one of its values |
| [`Settings`](#settings) | `rec` | settings as a pointer to rows and a count |
| [`State`](#state) | `rec` | the value of every mode of one set |

| Functions | |
| :--- | :--- |
| [`initial`](#initial) | every mode of `modes` at its initial value |
| [`takes`](#takes) | whether `v` is a value of `m` |
| [`holds`](#holds) | whether every setting of `all` is the value `s` holds its mode at, true for NO_SETTINGS |
| [`change`](#change) | `s` with the mode of `to` at its value |
| [`same`](#same) | whether `a` and `b` hold every mode of one set at the same value |
| [`flagged`](#flagged) | the setting the switch `flag` chooses among `modes`, turned on or off, none when no mode of theirs is so switched |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_MODES` | `u32` | `8` | the most modes a set declares, so the value of every mode is held without storage of its own |
| `NO_MODES` | `Modes` | `Modes{...}` | the modes of a set that reads its source one way |
| `NO_SETTINGS` | `Settings` | `Settings{...}` | no settings: what holds under every value of every mode, and what a caller states that starts every mode at its initial value |

## Types

### Value

```mach
pub rec Value {
    name: str;
}
```

one value of a mode

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its spelling in source, as risc-v's `pic` in `.option pic` |

### Values

```mach
pub rec Values {
    at:  **Value;
    len: u32;
}
```

values as a pointer to rows and a count

### Switch

```mach
pub rec Switch {
    flag: str;
    on:   *Value;
    off:  *Value;
    doc:  str;
}
```

a mode the command line turns on with `--flag` and off with `--no-flag`

| Field | Type | |
| :--- | :--- | :--- |
| `flag` | `str` | the flag's name, as `pic` |
| `on` | `*Value` | the value `--flag` starts the source at |
| `off` | `*Value` | the value `--no-flag` starts the source at |
| `doc` | `str` | one short line for the flag's help |

### Mode

```mach
pub rec Mode {
    name:    str;
    values:  Values;
    initial: *Value;
    switch:  *Switch;
}
```

one mode of a set

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, as `pic` |
| `values` | `Values` | every value it takes, at least two |
| `initial` | `*Value` | the value the source starts at when no flag chooses one, one of `values` |
| `switch` | `*Switch` | the flag that turns it on and off, nil for a mode no flag chooses |

### Modes

```mach
pub rec Modes {
    at:  **Mode;
    len: u32;
}
```

a set's modes as a pointer to rows and a count, at most MAX_MODES

### Setting

```mach
pub rec Setting {
    mode:  *Mode;
    value: *Value;
}
```

a mode at one of its values

### Settings

```mach
pub rec Settings {
    at:  *Setting;
    len: u32;
}
```

settings as a pointer to rows and a count

### State

```mach
pub rec State {
    modes:  *Modes;
    values: [MAX_MODES]*Value;
}
```

the value of every mode of one set

| Field | Type | |
| :--- | :--- | :--- |
| `modes` | `*Modes` | the set's modes |
| `values` | `[MAX_MODES]*Value` | the value of each, in the order of `modes` |

## Functions

### initial

```mach
pub fun initial(modes: *Modes) State
```

every mode of `modes` at its initial value

### takes

```mach
pub fun takes(m: *Mode, v: *Value) bool
```

whether `v` is a value of `m`

### holds

```mach
pub fun holds(s: *State, all: Settings) bool
```

whether every setting of `all` is the value `s` holds its mode at, true for NO_SETTINGS

### change

```mach
pub fun change(s: *State, to: Setting) bool
```

`s` with the mode of `to` at its value

| Parameter | |
| :--- | :--- |
| **returns** | whether the set declares the mode and the mode takes the value, `s` unchanged when not |

### same

```mach
pub fun same(a: *State, b: *State) bool
```

whether `a` and `b` hold every mode of one set at the same value

### flagged

```mach
pub fun flagged(modes: *Modes, flag: str, on: bool) opt[Setting]
```

the setting the switch `flag` chooses among `modes`, turned on or off, none when no mode of theirs is so switched

