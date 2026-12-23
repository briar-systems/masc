[masc](../README.md) / [syntax](README.md) / **name**

# masc.syntax.name

how a symbol's name is spelled in source text, bare or in quotes

a name is written bare when it reads as one name token: a letter, `_`, `.`
or `$`, then letters, digits, `_`, `.` and `$`, other than `.` alone. any
other name is written in double quotes, with `\` before each `"` and `\`
it holds. those are the only two escapes, so a quoted name that holds
another is refused. a name holding a line break or another control byte has
no spelling, as a statement ends at a line break.

an operand reads a bare `.` as the place and bare digits then `b` or `f` as
a numbered label's reference, and a quoted name as the symbol of exactly
its bytes, so `"."` and `"1b"` name symbols.

Source: [`src/syntax/name.mach`](../../../src/syntax/name.mach)

| Functions | |
| :--- | :--- |
| [`starts`](#starts) | whether `c` may start a bare name |
| [`continues`](#continues) | whether `c` may continue a bare name |
| [`plain`](#plain) | whether `name` is written bare: it reads as one name token, and not `.`, which bare is the place |
| [`spellable`](#spellable) | whether `name` can be written at all: it holds no control byte |
| [`reserved`](#reserved) | whether `name`, written bare, is one an operand reads as no symbol's name: `.`, the place, or digits and `b` or `f`, a numbered label's reference |
| [`stemmed`](#stemmed) | the stem followed by `number` in decimal, written to `to`, answering how long it is |
| [`escaped`](#escaped) | whether `c` takes a backslash before it in a quoted name |
| [`quoted`](#quoted) | the length of the quoted name at `at` of `text`, which ends at `end`, its quotes with it |
| [`escapes`](#escapes) | whether the `len` bytes of a quoted name between its quotes, at `text`, hold an escape |
| [`unquote`](#unquote) | the name the `len` bytes between a quoted name's quotes, at `text`, spell, written to `out`, which holds `len` bytes |

---

## Functions

### starts

```mach
pub fun starts(c: u8) bool
```

whether `c` may start a bare name

### continues

```mach
pub fun continues(c: u8) bool
```

whether `c` may continue a bare name

### plain

```mach
pub fun plain(name: View) bool
```

whether `name` is written bare: it reads as one name token, and not `.`, which bare is the place

### spellable

```mach
pub fun spellable(name: View) bool
```

whether `name` can be written at all: it holds no control byte

### reserved

```mach
pub fun reserved(name: View) bool
```

whether `name`, written bare, is one an operand reads as no symbol's name: `.`, the place, or digits and `b` or `f`,
a numbered label's reference. written in quotes it is the symbol of its name

### stemmed

```mach
pub fun stemmed(stem: str, number: u32, to: *u8) usize
```

the stem followed by `number` in decimal, written to `to`, answering how long it is

### escaped

```mach
pub fun escaped(c: u8) bool
```

whether `c` takes a backslash before it in a quoted name

### quoted

```mach
pub fun quoted(text: *u8, at: usize, end: usize) usize
```

the length of the quoted name at `at` of `text`, which ends at `end`, its quotes with it. 0 when no quote opens one
there or none closes it before the end or a line break

### escapes

```mach
pub fun escapes(text: *u8, len: usize) bool
```

whether the `len` bytes of a quoted name between its quotes, at `text`, hold an escape

### unquote

```mach
pub fun unquote(text: *u8, len: usize, out: *u8) opt[usize]
```

the name the `len` bytes between a quoted name's quotes, at `text`, spell, written to `out`, which holds `len`
bytes. its length, none for an escape of a byte other than `"` and `\`

