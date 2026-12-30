[masc](../README.md) / [syntax](README.md) / **write**

# masc.syntax.write

writing instruction text: the output, the refusals, and the operands spelled from their one table

registers are written by their register row's name and enumerants and
conditions by their members' names, the same tables `masc.syntax.read`
reads them from.

Source: [`src/syntax/write.mach`](../../../src/syntax/write.mach)

Uses types from [`masc.core.field`](../core/field.md), [`masc.core.operand`](../core/operand.md), [`masc.core.register`](../core/register.md), [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`refuse`](#refuse) | a refusal of `message` about operand `op`, at the output's end |
| [`bytes`](#bytes) | `len` bytes of `text` appended |
| [`text`](#text) | `text` appended |
| [`view`](#view) | the view `v` appended |
| [`name`](#name) | symbol name `v` appended, bare or in quotes as `masc.syntax.name` spells it, quoted also where a register would be read instead, refused for operand `op` when it has no spelling |
| [`escaped`](#escaped) | the bytes of `v` appended as a quoted name holds them, with `\` before each `masc.syntax.name` escapes |
| [`decimal`](#decimal) | `value` appended in decimal, signed |
| [`unsigned`](#unsigned) | `value` appended in decimal, unsigned |
| [`hexadecimal`](#hexadecimal) | `value` appended in hexadecimal after 0x |
| [`wide`](#wide) | the `len` bytes at `data`, least significant first, appended as one number in hexadecimal after 0x, with no leading zero digit |
| [`register_name`](#register_name) | the register `reg` appended by its first alias when the syntax writes aliases and the register has one, else by its row's name, and by the syntax's register hook when no row names it |
| [`enumeration`](#enumeration) | the value `value` of `e` appended by its members' names, a mask's members joined by the syntax's join in member order, or by number after the syntax's number text where no member names it and `e` admits it by number |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SPELLING` | `str` | `"value has no spelling"` | the refusal of a value no table or hook spells |

## Functions

### refuse

```mach
pub fun refuse(w: *masc.core.syntax.Writer, message: str, op: u8) err[masc.core.field.Refusal]
```

a refusal of `message` about operand `op`, at the output's end

### bytes

```mach
pub fun bytes(w: *masc.core.syntax.Writer, text: *u8, len: usize) err[masc.core.field.Refusal]
```

`len` bytes of `text` appended

### text

```mach
pub fun text(w: *masc.core.syntax.Writer, text: str) err[masc.core.field.Refusal]
```

`text` appended

### view

```mach
pub fun view(w: *masc.core.syntax.Writer, v: View) err[masc.core.field.Refusal]
```

the view `v` appended

### name

```mach
pub fun name(w: *masc.core.syntax.Writer, v: View, op: u8) err[masc.core.field.Refusal]
```

symbol name `v` appended, bare or in quotes as `masc.syntax.name` spells it, quoted also where a register would
be read instead, refused for operand `op` when it has no spelling

### escaped

```mach
pub fun escaped(w: *masc.core.syntax.Writer, v: View) err[masc.core.field.Refusal]
```

the bytes of `v` appended as a quoted name holds them, with `\` before each `masc.syntax.name` escapes. the caller
writes the quotes, and refuses a name with no spelling first (`spell.spellable`)

### decimal

```mach
pub fun decimal(w: *masc.core.syntax.Writer, value: i64) err[masc.core.field.Refusal]
```

`value` appended in decimal, signed

### unsigned

```mach
pub fun unsigned(w: *masc.core.syntax.Writer, value: u64) err[masc.core.field.Refusal]
```

`value` appended in decimal, unsigned

### hexadecimal

```mach
pub fun hexadecimal(w: *masc.core.syntax.Writer, value: u64) err[masc.core.field.Refusal]
```

`value` appended in hexadecimal after 0x

### wide

```mach
pub fun wide(w: *masc.core.syntax.Writer, data: *u8, len: u32) err[masc.core.field.Refusal]
```

the `len` bytes at `data`, least significant first, appended as one number in hexadecimal after 0x, with no leading
zero digit

### register_name

```mach
pub fun register_name(w: *masc.core.syntax.Writer, reg: masc.core.register.Id, op: u8) err[masc.core.field.Refusal]
```

the register `reg` appended by its first alias when the syntax writes aliases and the register has one, else by its row's name,
and by the syntax's register hook when no row names it. a tuple is spelled by its first member, as an even pair by its
even register

### enumeration

```mach
pub fun enumeration(w: *masc.core.syntax.Writer, e: *masc.core.operand.Enumeration, value: u32, op: u8) err[masc.core.field.Refusal]
```

the value `value` of `e` appended by its members' names, a mask's members joined by the syntax's join in member order,
or by number after the syntax's number text where no member names it and `e` admits it by number

