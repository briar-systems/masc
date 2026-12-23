[masc](../README.md) / [cli](README.md) / **layout**

# masc.cli.layout

how every line the command line prints for a person is laid out: results, rows of columns, and
the one written form of a duration, a size and a count, as mach, mirl and mink lay theirs out

a row is cells in columns. each column has a width, sits its cells left or right, and has the
spaces that part it from the column before. a blank cell keeps its column, so the cells after it
stay in theirs, and a row never ends in spaces: padding is written only when text follows it.

a number is rounded to the nearest of its last digit, and shows a tenth while it is under ten of
its unit: a size is exact bytes below a KiB, then KiB, MiB or GiB (`1.5 KiB`, `51 KiB`); a
measured duration is microseconds below a millisecond, milliseconds below a second (`1.5ms`,
`468ms`), seconds to a tenth below a minute (`18.5s`), then minutes and whole seconds. a count of
one takes the singular noun.

a result is a verb from one closed table and what it acted on, on one line, then its fields
beneath it, one a line, indented INDENT, each key padded to the block's widest and GAP before its
value. a field with nothing to say is left out, so a count of zero is never printed.

Source: [`src/cli/layout.mach`](../../../src/cli/layout.mach)

Uses types from [`masc.tool.text`](../tool/text.md).

| Type | | |
| :--- | :--- | :--- |
| [`Align`](#align) | `def` | where a cell sits in its column |
| [`Column`](#column) | `rec` | one column of a block |
| [`Text`](#text) | `rec` | storage one written value lives in while its line is written |
| [`Value`](#value) | `rec` | storage one field's value lives in while its result is written, and how much is in it |
| [`Verb`](#verb) | `def` | what a result says was done, the word that opens it |
| [`Field`](#field) | `rec` | one line of a result's block: what the value is, then the value |

| Functions | |
| :--- | :--- |
| [`fit`](#fit) | widen a column to hold `s` |
| [`row`](#row) | write a row's cells in their columns and end the line |
| [`spaces`](#spaces) | write n spaces |
| [`value_init`](#value_init) | v emptied, to be written by `add` |
| [`add`](#add) | `s` added to what v holds, what does not fit dropped |
| [`value_of`](#value_of) | what v holds, nil when it holds nothing |
| [`count`](#count) | a count in decimal |
| [`nonzero`](#nonzero) | a count as a field's value: nil for none, which leaves the field out |
| [`counted`](#counted) | a count with its noun, as `11 lines` |
| [`duration`](#duration) | a measured duration, rounded to the nearest of its last digit: a tenth below ten of microseconds or milliseconds and whole above, seconds to a tenth below a minute, then minutes and whole seconds |
| [`size`](#size) | a size in bytes: exact below a KiB, then the largest binary unit it holds one of, rounded to the nearest tenth below ten of the unit and to the nearest whole above |
| [`noun`](#noun) | the noun a count takes |
| [`result`](#result) | a result: its verb and what it acted on on one line, then each field that has a value on a line of its own, indented INDENT, its key padded to the widest key shown and GAP before its value |
| [`shown_path`](#shown_path) | a path as a result shows it, without a leading `./` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEFT` | `Align` | `0` |  |
| `RIGHT` | `Align` | `1` |  |
| `GAP` | `usize` | `2` | the spaces between two columns, unless a column states its own |
| `TEXT_CAP` | `usize` | `48` | the room one written number, duration or size takes, its terminator included |
| `VALUE_CAP` | `usize` | `256` | the room one field's value takes when it is written of parts, as `linux-x86_64`, its terminator included |
| `ASSEMBLED` | `Verb` | `0` |  |
| `DISASSEMBLED` | `Verb` | `1` |  |
| `LISTED` | `Verb` | `2` |  |
| `VERIFIED` | `Verb` | `3` |  |
| `FAILED` | `Verb` | `4` |  |
| `INDENT` | `usize` | `2` | the spaces a result's fields are indented by |

## Types

### Align

```mach
pub def Align: u8
```

where a cell sits in its column

### Column

```mach
pub rec Column {
    width: usize;
    align: Align;
    gap:   usize;
}
```

one column of a block

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `usize` | the cells' room; a longer cell takes more and pushes the rest of its row |
| `align` | `Align` | LEFT or RIGHT |
| `gap` | `usize` | the spaces before the column; the first column's gap indents the row |

### Text

```mach
pub rec Text {
    bytes: [TEXT_CAP]u8;
}
```

storage one written value lives in while its line is written

### Value

```mach
pub rec Value {
    bytes: [VALUE_CAP]u8;
    len:   usize;
}
```

storage one field's value lives in while its result is written, and how much is in it

### Verb

```mach
pub def Verb: u8
```

what a result says was done, the word that opens it

### Field

```mach
pub rec Field {
    key:   str;
    value: str;
}
```

one line of a result's block: what the value is, then the value

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the field's name, as `time` |
| `value` | `str` | what the result has for it, nil or empty for nothing, which leaves the field out |

## Functions

### fit

```mach
pub fun fit(c: *Column, s: str)
```

widen a column to hold `s`

### row

```mach
pub fun row(t: *masc.tool.text.Text, cols: *Column, texts: *str, n: usize)
```

write a row's cells in their columns and end the line

| Parameter | |
| :--- | :--- |
| `t` | where the row goes |
| `cols` | the block's columns |
| `texts` | one text per column, nil or empty for a blank cell |
| `n` | how many columns |

### spaces

```mach
pub fun spaces(t: *masc.tool.text.Text, n: usize)
```

write n spaces

### value_init

```mach
pub fun value_init(v: *Value)
```

v emptied, to be written by `add`

### add

```mach
pub fun add(v: *Value, s: str)
```

`s` added to what v holds, what does not fit dropped

### value_of

```mach
pub fun value_of(v: *Value) str
```

what v holds, nil when it holds nothing

### count

```mach
pub fun count(t: *Text, n: u64) str
```

a count in decimal

### nonzero

```mach
pub fun nonzero(t: *Text, n: u64) str
```

a count as a field's value: nil for none, which leaves the field out

### counted

```mach
pub fun counted(t: *Text, n: u64, one: str, many: str) str
```

a count with its noun, as `11 lines`

### duration

```mach
pub fun duration(t: *Text, d: std.chrono.duration.Duration) str
```

a measured duration, rounded to the nearest of its last digit: a tenth below ten of
microseconds or milliseconds and whole above, seconds to a tenth below a minute, then minutes
and whole seconds. zero is `0us`

### size

```mach
pub fun size(t: *Text, bytes: u64) str
```

a size in bytes: exact below a KiB, then the largest binary unit it holds one of, rounded to
the nearest tenth below ten of the unit and to the nearest whole above

### noun

```mach
pub fun noun(n: u64, one: str, many: str) str
```

the noun a count takes

### result

```mach
pub fun result(t: *masc.tool.text.Text, v: Verb, subject: str, fields: *Field, n: usize)
```

a result: its verb and what it acted on on one line, then each field that has a value on a line
of its own, indented INDENT, its key padded to the widest key shown and GAP before its value

| Parameter | |
| :--- | :--- |
| `t` | where the result goes |
| `v` | what was done |
| `subject` | what it was done to |
| `fields` | the result's fields in the order they show, n of them |

### shown_path

```mach
pub fun shown_path(p: str) str
```

a path as a result shows it, without a leading `./`

