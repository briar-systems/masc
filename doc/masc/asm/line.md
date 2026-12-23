[masc](../README.md) / [asm](README.md) / **line**

# masc.asm.line

the line directives, a layer of rows over the calls of `masc.emit.line`

`.file` states a file of the table, in its DWARF 5 form with a directory and
a checksum, `.file 0 "dir" "name" md5 0x...`, or the older `.file N "name"`,
and `.loc` states a location with its flags. both only read their text and
make the calls mirl makes with none, so a location is attached to the
builder's position, the start of the next instruction or data, and its row is
stated on the object at its final offset. a `.loc` naming a file not in the table is
refused where it is read. a file is numbered as the table is, from 0, each
directly after the last.

`.file "name"` with no number is no file of the table: it names the source
file the object is of, a local symbol of the source kind the builder states.
a location's `view` is refused, as the row's view is a fact of mink's line
model, which masc does not state yet.

a source that states locations refers to the table they make by the name of
the section the format writes it to, as `.long .debug_line` does on ELF.

the layer holds the line facts and the two registers that hold from one
`.loc` to the next, is_stmt and the instruction set variant. its state is
the caller's, kept as long as the assembler is.

Source: [`src/asm/line.mach`](../../../src/asm/line.mach)

Uses types from [`masc.asm.model`](model.md), [`masc.emit.line`](../emit/line.md).

| Type | | |
| :--- | :--- | :--- |
| [`Context`](#context) | `rec` | the state of the layer |

| Functions | |
| :--- | :--- |
| [`init`](#init) | the state of a layer over an object, empty |
| [`dnit`](#dnit) | give back what the state owns |
| [`layer`](#layer) | the layer of the line rows over the state `c`, whose records the builder states when it finishes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OUT_OF_ORDER` | `str` | `"the file is not numbered directly after the last"` | why a `.file` or `.loc` is refused |
| `NOT_A_COUNT` | `str` | `"a number from 0 to 4294967295 is expected here"` |  |
| `NOT_A_STMT` | `str` | `"0 or 1 is expected here"` |  |
| `NOT_A_DIGEST` | `str` | `"32 hexadecimal digits are expected here"` |  |
| `NOT_A_FLAG` | `str` | `"a location has no such flag"` |  |
| `FLAG_TWICE` | `str` | `"the flag is stated twice"` |  |
| `NO_VIEW` | `str` | `"a location's view is not supported yet"` |  |

## Types

### Context

```mach
pub rec Context {
    lines: masc.emit.line.Lines;
    stmt:  bool;
    isa:   u32;
}
```

the state of the layer

| Field | Type | |
| :--- | :--- | :--- |
| `lines` | `masc.emit.line.Lines` | the line facts the directives state |
| `stmt` | `bool` | is_stmt, as the last `.loc` left it |
| `isa` | `u32` | the instruction set variant, as the last `.loc` left it |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Context
```

the state of a layer over an object, empty

### dnit

```mach
pub fun dnit(c: *Context)
```

give back what the state owns

### layer

```mach
pub fun layer(c: *Context) masc.asm.model.Layer
```

the layer of the line rows over the state `c`, whose records the builder states when it finishes

