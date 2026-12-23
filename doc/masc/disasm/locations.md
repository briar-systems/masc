[masc](../README.md) / [disasm](README.md) / **locations**

# masc.disasm.locations

Source: [`src/disasm/locations.mach`](../../../src/disasm/locations.mach)

| Functions | |
| :--- | :--- |
| [`copy_line`](#copy_line) | the `.copy name, identity` a copy's group states by its signature, nothing for a group whose signature is no copy's |
| [`line_rows`](#line_rows) | every row of the object's line sequences in place order, refused for a sequence the line directives do not state |
| [`files`](#files) | the object's file table as the `.file` lines of the line directives |
| [`rows_at`](#rows_at) | the rows of `section` at `at` written as their `.loc` lines, which the statement at `at` must follow |
| [`next_row`](#next_row) | the offset of the next row of `section`, `none` when it has no more before it |

---

## Functions

### copy_line

```mach
pub fun copy_line(d: *Disasm, g: *mink.model.object.Group)
```

the `.copy name, identity` a copy's group states by its signature, nothing for a group whose signature is no copy's

### line_rows

```mach
pub fun line_rows(d: *Disasm) err[mink.base.fail.Fail]
```

every row of the object's line sequences in place order, refused for a sequence the line directives do not state

### files

```mach
pub fun files(d: *Disasm) err[mink.base.fail.Fail]
```

the object's file table as the `.file` lines of the line directives

### rows_at

```mach
pub fun rows_at(d: *Disasm, section: u32, at: u64) err[mink.base.fail.Fail]
```

the rows of `section` at `at` written as their `.loc` lines, which the statement at `at` must follow

### next_row

```mach
pub fun next_row(d: *Disasm, section: u32, none: u64) u64
```

the offset of the next row of `section`, `none` when it has no more before it

