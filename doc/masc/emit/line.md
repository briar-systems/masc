[masc](../README.md) / [emit](README.md) / **line**

# masc.emit.line

the line facts of an object: a file table and one location per run of instructions, as calls on the builder

mirl states its source places here, in memory and with no text, and the
assembler's `.file` and `.loc` directives are only a front end over the same
calls. a file is a directory, a name and optionally an md5 checksum, and a
location is a file, a line, a column and the flags of one row of the line
table. a location attaches to the builder's position, a label placed at the
start of the next instruction or data emitted, and never to an offset the
caller computes: the builder alone knows where the instructions lie once
relaxation and compression have settled.

the facts are also text: `put_file` and `put_loc` write a file and a
location as the `.file` and `.loc` the assembler reads back to them, which
the builder's listing writes of these facts and the disassembler of an
object's line records.

the facts are stated on mink's object as its neutral line records, by a
writer the first location adds to the builder: once the object is made from
the final layout, every file of the table enters the object's file table, and
each section that holds locations gets one sequence from its first location
to the section's end, with a row at the final section offset of each
location. masc writes no line table bytes. a format's lowering of the
records, DWARF 5 `.debug_line` or CodeView lines, is mink's, and so is how an
advance across code the linker may resize is relocated.

Source: [`src/emit/line.mach`](../../../src/emit/line.mach)

Uses types from [`masc.build.refusal`](../build/refusal.md), [`masc.build.state`](../build/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Source`](#source) | `rec` | a file of the table, as the caller states it |
| [`Location`](#location) | `rec` | one row of the line table |
| [`Mark`](#mark) | `rec` | a location and the label that places it |
| [`Lines`](#lines) | `rec` | the line facts of one object |
| [`Spoken`](#spoken) | `rec` | what a run of `.loc` lines carries from one to the next, as the assembler reads them: is_stmt and the instruction set variant the last left |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the line facts of an object, empty |
| [`dnit`](#dnit) | give back everything the facts own |
| [`file`](#file) | the file `s` added to the table at the next index, which is returned |
| [`file_count`](#file_count) | how many files the table holds |
| [`file_at`](#file_at) | the file at index `index` of the table, as it was stated |
| [`mark_count`](#mark_count) | how many locations are attached |
| [`mark_at`](#mark_at) | the location attached `i`th, with the label that places it |
| [`put_unsigned`](#put_unsigned) | `value` appended to `out` in decimal |
| [`put_string`](#put_string) | `v` appended to `out` in quotes as the assembler's strings read it back to its bytes: a quote and a backslash after a backslash, a control byte and delete as `\` and three octal digits, every other byte as itself |
| [`put_file`](#put_file) | `.file index "directory" "name" md5 0x...` appended to `out` as a line, the directory left out when it is empty and the checksum when there is none, which the assembler's `.file` reads back to `s` at `index` of the table |
| [`put_loc`](#put_loc) | `.loc file line column` and its flags appended to `out` as a line, is_stmt and isa only where they differ from what `spoken` holds, which it is left at, so the assembler's `.loc` reads the line back to `loc` |
| [`location`](#location-1) | the location `loc` attached to the start of the next instruction or data emitted into the builder's current section, which is where mirl states it, just before its run |
| [`of`](#of) | the line facts attached to `b`, nil for none, found by the writer the first location added |
| [`table_section`](#table_section) | the name of the section format `format` writes a line table to, which assembly text names the table by, none for one with no table, as CodeView's lines are |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNKNOWN_FILE` | `str` | `"location names a file not in the file table"` | why a line fact is refused |
| `NO_NAME` | `str` | `"file has no name"` |  |
| `TWO_BUILDERS` | `str` | `"line facts attached to more than one builder"` |  |
| `CHECKSUM` | `str` | `"file stated again with another checksum"` |  |
| `END_COLUMN` | `str` | `"location with an end column, which no .loc states"` |  |
| `UNSPOKEN` | `Spoken` | `Spoken{...}` | what holds before the first `.loc` |

## Types

### Source

```mach
pub rec Source {
    directory: View;
    name:      View;
    md5:       opt[mink.model.line.Md5];
}
```

a file of the table, as the caller states it

| Field | Type | |
| :--- | :--- | :--- |
| `directory` | `View` | the directory it is in, empty for the compilation directory |
| `name` | `View` | its name |
| `md5` | `opt[mink.model.line.Md5]` | its checksum, absent when the producer has none |

### Location

```mach
pub rec Location {
    file:          u32;
    line:          u32;
    column:        u32;
    end_column:    opt[u32];
    flags:         mink.model.line.Flags;
    isa:           u32;
    discriminator: u32;
}
```

one row of the line table

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `u32` | the file's index in the table |
| `line` | `u32` | the line, from one |
| `column` | `u32` | the column, from one, 0 for none |
| `end_column` | `opt[u32]` | the column the row's code ends at on its line, none when the producer states none, refused by mink when it is before `column`. CodeView writes it, and DWARF has no place for it |
| `flags` | `mink.model.line.Flags` | the flags of the row, as mink's line model states them |
| `isa` | `u32` | the instruction set variant, 0 for the default |
| `discriminator` | `u32` | which of the blocks of one line the row is of, 0 for none |

### Mark

```mach
pub rec Mark {
    at:  masc.build.state.Label;
    loc: Location;
}
```

a location and the label that places it

### Lines

```mach
pub rec Lines {
    a:       *std.allocator.Allocator;
    keys:    mink.base.intern.Interner;
    sums:    std.collections.vector.Vector[opt[mink.model.line.Md5]];
    files:   std.collections.vector.Vector[u32];
    scratch: std.collections.vector.Vector[u8];
    marks:   std.collections.vector.Vector[Mark];
    builder: *masc.build.state.Builder;
}
```

the line facts of one object

a file is keyed by its directory and name, so a file stated again is found
by one lookup. a key is the directory's length in 8 bytes, the directory,
then the name, which no other directory and name spell

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator |
| `keys` | `mink.base.intern.Interner` | the key of every distinct file |
| `sums` | `std.collections.vector.Vector[opt[mink.model.line.Md5]]` | per key, the checksum its file states |
| `files` | `std.collections.vector.Vector[u32]` | the file table, each file its key's index |
| `scratch` | `std.collections.vector.Vector[u8]` | room to spell a key in |
| `marks` | `std.collections.vector.Vector[Mark]` | the locations in the order they were attached |
| `builder` | `*masc.build.state.Builder` | the builder they are attached to, nil before the first |

### Spoken

```mach
pub rec Spoken {
    stmt: bool;
    isa:  u32;
}
```

what a run of `.loc` lines carries from one to the next, as the assembler reads them: is_stmt and the instruction set
variant the last left

## Functions

### make

```mach
pub fun make(a: *std.allocator.Allocator) Lines
```

the line facts of an object, empty

### dnit

```mach
pub fun dnit(l: *Lines)
```

give back everything the facts own

### file

```mach
pub fun file(l: *Lines, s: Source) res[u32, masc.build.refusal.Refusal]
```

the file `s` added to the table at the next index, which is returned. a file the table holds under the same directory
and name is the same file, as a first file numbered 1 is also file 0, and is refused when it states another checksum

### file_count

```mach
pub fun file_count(l: *Lines) u32
```

how many files the table holds

### file_at

```mach
pub fun file_at(l: *Lines, index: u32) Source
```

the file at index `index` of the table, as it was stated

### mark_count

```mach
pub fun mark_count(l: *Lines) usize
```

how many locations are attached

### mark_at

```mach
pub fun mark_at(l: *Lines, i: usize) *Mark
```

the location attached `i`th, with the label that places it

### put_unsigned

```mach
pub fun put_unsigned(out: *std.collections.vector.Vector[u8], value: u64) bool
```

`value` appended to `out` in decimal

| Parameter | |
| :--- | :--- |
| **returns** | whether `out` grew to hold it |

### put_string

```mach
pub fun put_string(out: *std.collections.vector.Vector[u8], v: View) bool
```

`v` appended to `out` in quotes as the assembler's strings read it back to its bytes: a quote and a backslash after a
backslash, a control byte and delete as `\` and three octal digits, every other byte as itself

| Parameter | |
| :--- | :--- |
| **returns** | whether `out` grew to hold it |

### put_file

```mach
pub fun put_file(out: *std.collections.vector.Vector[u8], index: u32, s: Source) err[str]
```

`.file index "directory" "name" md5 0x...` appended to `out` as a line, the directory left out when it is empty and
the checksum when there is none, which the assembler's `.file` reads back to `s` at `index` of the table

| Parameter | |
| :--- | :--- |
| **returns** | ok, or what could not be written, with `out` grown by part of the line |

### put_loc

```mach
pub fun put_loc(out: *std.collections.vector.Vector[u8], loc: Location, spoken: *Spoken) err[str]
```

`.loc file line column` and its flags appended to `out` as a line, is_stmt and isa only where they differ from what
`spoken` holds, which it is left at, so the assembler's `.loc` reads the line back to `loc`. a location with an end
column is refused, as no `.loc` states one

| Parameter | |
| :--- | :--- |
| **returns** | ok, or what could not be written, with `out` grown by part of the line |

### location

```mach
pub fun location(l: *Lines, b: *masc.build.state.Builder, loc: Location) err[masc.build.refusal.Refusal]
```

the location `loc` attached to the start of the next instruction or data emitted into the builder's current section,
which is where mirl states it, just before its run. alignment between is not part of the run, and a location neither
follows in its section is refused when the builder finishes. the first location adds the writer of the line records to
the builder

### of

```mach
pub fun of(b: *masc.build.state.Builder) *Lines
```

the line facts attached to `b`, nil for none, found by the writer the first location added

### table_section

```mach
pub fun table_section(formats: *mink.format.registry.Registry, format: *mink.catalog.format.Format) opt[str]
```

the name of the section format `format` writes a line table to, which assembly text names the table by, none for one
with no table, as CodeView's lines are

