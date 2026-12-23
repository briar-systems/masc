[masc](../README.md) / [tool](README.md) / **text**

# masc.tool.text

text built piece by piece: a growing buffer whose first refused growth sticks

diagnostics, help pages, listings and tool arguments are written piece by
piece. a piece the allocator refuses marks the text failed and every later
piece is dropped, so a writer checks `failed` once, when the text is done,
rather than after every piece.

Source: [`src/tool/text.mach`](../../../src/tool/text.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Text`](#text) | `rec` | a text being built |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty text over `a` |
| [`clear`](#clear) | the text emptied for reuse, its failure kept |
| [`byte`](#byte) | one byte appended |
| [`bytes`](#bytes) | `len` bytes at `p` appended |
| [`put`](#put) | `s` appended |
| [`view`](#view) | the view `v` appended |
| [`decimal`](#decimal) | `n` appended in decimal, signed |
| [`dnit`](#dnit) | give back what the text holds |

---

## Types

### Text

```mach
pub rec Text {
    out:    std.collections.vector.Vector[u8];
    failed: bool;
}
```

a text being built

| Field | Type | |
| :--- | :--- | :--- |
| `out` | `std.collections.vector.Vector[u8]` | the bytes so far, never holding a terminator, which only `copy` adds to its copy |
| `failed` | `bool` | whether a growth was refused, after which nothing more is written |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Text
```

an empty text over `a`

### clear

```mach
pub fun clear(t: *Text)
```

the text emptied for reuse, its failure kept

### byte

```mach
pub fun byte(t: *Text, c: u8)
```

one byte appended

### bytes

```mach
pub fun bytes(t: *Text, p: *u8, len: usize)
```

`len` bytes at `p` appended

### put

```mach
pub fun put(t: *Text, s: str)
```

`s` appended

### view

```mach
pub fun view(t: *Text, v: View)
```

the view `v` appended

### decimal

```mach
pub fun decimal(t: *Text, n: i64)
```

`n` appended in decimal, signed

### dnit

```mach
pub fun dnit(t: *Text)
```

give back what the text holds

