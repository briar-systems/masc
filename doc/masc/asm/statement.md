[masc](../README.md) / [asm](README.md) / **statement**

# masc.asm.statement

the statements the listing and the disassembler both write

each writer takes plain facts, which the builder's record gathers for the
listing and the object model for the disassembler, so a format rule of the
text is stated once. the words are the dialect's and `masc.asm.core`'s, and
the mach-o and coff section headers are that module's too.

Source: [`src/asm/statement.mach`](../../../src/asm/statement.mach)

Uses types from [`masc.build.state`](../build/state.md), [`masc.core.source`](../core/source.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Sink`](#sink) | `rec` | the text being written |
| [`Elf`](#elf) | `rec` | the facts of a `.section` line of the elf grammar |

| Functions | |
| :--- | :--- |
| [`put_bytes`](#put_bytes) | `n` bytes at `p` appended |
| [`put`](#put) | `text` appended |
| [`put_view`](#put_view) | the view `v` appended |
| [`put_char`](#put_char) | the byte `c` appended |
| [`put_unsigned`](#put_unsigned) | `value` appended in decimal |
| [`put_signed`](#put_signed) | `value` appended in decimal, signed |
| [`put_hex`](#put_hex) | the byte `b` appended as `0x` and two hex digits |
| [`put_string`](#put_string) | `v` appended in quotes as the assembler's strings read it back (`masc.emit.line.put_string`) |
| [`put_symbol`](#put_symbol) | symbol name `name` appended bare or in quotes, as `masc.syntax.name` spells it |
| [`put_section_name`](#put_section_name) | the section or group name `name` appended, bare or as a string |
| [`word`](#word) | the statement of the one word `word` |
| [`region`](#region) | the directive of the dialect's `regions` that begins a region of the kind `kind` |
| [`hint`](#hint) | the directive of the dialect's `hints` opened on the kind `kind`, for `hint_place` to follow and the caller to end |
| [`hint_place`](#hint_place) | the label `name` before instruction `k` of the hint opened last |
| [`symbol_directive`](#symbol_directive) | the directive `name` opened on the symbol `symbol`, for the caller to end |
| [`marks`](#marks) | the directives of the dialect `d` for `a` that mark the symbol `symbol` by the bits `bits` (`dialect.Marking`) |
| [`directive_head`](#directive_head) | directive `d` of the dialect opened as a statement, its name and its word |
| [`directive_line`](#directive_line) | directive `d` of the dialect written as a whole statement |
| [`restatement`](#restatement) | the restatement `d` opened up to where the selection it states is written, after a comma when it has a word |
| [`symbol_type`](#symbol_type) | the `.type` of `symbol`, the type spelled `spelling` after the dialect's mark |
| [`function_definition`](#function_definition) | the coff definition that types `symbol` of storage class `class` a function |
| [`common`](#common) | the `.comm` of `symbol`, of `size` bytes, its alignment as the dialect's operand states it |
| [`elf_section`](#elf_section) | the `.section` line of the elf grammar stating `e` |
| [`release`](#release) | the directive that states the system and versions `r` of the object: mach-o's `.macosx_version_min` for its older command, else `.build_version` |
| [`copy`](#copy) | the `.copy name, identity` a copy signed `signature` is stated by |
| [`bridge_section`](#bridge_section) | the section the dialect states bridges in, `name`, entered |
| [`bridge`](#bridge) | one bridge: the index of the symbol it serves, that of its thunk, and the type word `code` of its role in the dialect's four-byte data directive `datum` |

---

## Types

### Sink

```mach
pub rec Sink {
    out:  *std.collections.vector.Vector[u8];
    full: bool;
}
```

the text being written

| Field | Type | |
| :--- | :--- | :--- |
| `out` | `*std.collections.vector.Vector[u8]` | the bytes written so far |
| `full` | `bool` | whether it failed to grow or to take a statement, which its owner refuses once it is done |

### Elf

```mach
pub rec Elf {
    name:      View;
    flags:     View;
    link:      opt[View];
    group:     opt[View];
    type_mark: u8;
    type:      str;
    entsize:   u64;
    unique:    opt[str];
    number:    u64;
}
```

the facts of a `.section` line of the elf grammar

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | the section's name |
| `flags` | `View` | its flag letters, those of its order and group apart |
| `link` | `opt[View]` | the symbol naming the section it is ordered after, none for one in no order |
| `group` | `opt[View]` | the signature of its comdat group, none for one in no group |
| `type_mark` | `u8` | the byte the dialect marks a type with |
| `type` | `str` | the section's type |
| `entsize` | `u64` | the size of its entries, 0 for none |
| `unique` | `opt[str]` | the dialect's word that opens a section apart from another of its name, none for one that needs none |
| `number` | `u64` | the number that tells it apart, read with `unique` |

## Functions

### put_bytes

```mach
pub fun put_bytes(s: *Sink, p: *u8, n: usize)
```

`n` bytes at `p` appended

### put

```mach
pub fun put(s: *Sink, text: str)
```

`text` appended

### put_view

```mach
pub fun put_view(s: *Sink, v: View)
```

the view `v` appended

### put_char

```mach
pub fun put_char(s: *Sink, c: u8)
```

the byte `c` appended

### put_unsigned

```mach
pub fun put_unsigned(s: *Sink, value: u64)
```

`value` appended in decimal

### put_signed

```mach
pub fun put_signed(s: *Sink, value: i64)
```

`value` appended in decimal, signed

### put_hex

```mach
pub fun put_hex(s: *Sink, b: u8)
```

the byte `b` appended as `0x` and two hex digits

### put_string

```mach
pub fun put_string(s: *Sink, v: View)
```

`v` appended in quotes as the assembler's strings read it back (`masc.emit.line.put_string`)

### put_symbol

```mach
pub fun put_symbol(s: *Sink, name: View)
```

symbol name `name` appended bare or in quotes, as `masc.syntax.name` spells it. the caller refuses a name with no
spelling first, so one that reaches here fails the text

### put_section_name

```mach
pub fun put_section_name(s: *Sink, name: View)
```

the section or group name `name` appended, bare or as a string

### word

```mach
pub fun word(s: *Sink, word: str)
```

the statement of the one word `word`

### region

```mach
pub fun region(s: *Sink, regions: *masc.format.dialect.Regions, kind: *masc.format.dialect.Region)
```

the directive of the dialect's `regions` that begins a region of the kind `kind`

### hint

```mach
pub fun hint(s: *Sink, hints: *masc.format.dialect.Hints, kind: *masc.format.dialect.Hint)
```

the directive of the dialect's `hints` opened on the kind `kind`, for `hint_place` to follow and the caller to end

### hint_place

```mach
pub fun hint_place(s: *Sink, k: u32, name: View)
```

the label `name` before instruction `k` of the hint opened last

### symbol_directive

```mach
pub fun symbol_directive(s: *Sink, name: str, symbol: View)
```

the directive `name` opened on the symbol `symbol`, for the caller to end

### marks

```mach
pub fun marks(s: *Sink, d: *masc.format.dialect.Dialect, a: *mink.catalog.arch.Arch, bits: u64, symbol: View)
```

the directives of the dialect `d` for `a` that mark the symbol `symbol` by the bits `bits` (`dialect.Marking`)

### directive_head

```mach
pub fun directive_head(s: *Sink, d: *masc.core.source.Directive)
```

directive `d` of the dialect opened as a statement, its name and its word

### directive_line

```mach
pub fun directive_line(s: *Sink, d: *masc.core.source.Directive)
```

directive `d` of the dialect written as a whole statement

### restatement

```mach
pub fun restatement(s: *Sink, d: *masc.core.source.Directive)
```

the restatement `d` opened up to where the selection it states is written, after a comma when it has a word

### symbol_type

```mach
pub fun symbol_type(s: *Sink, symbol: View, mark: u8, spelling: str)
```

the `.type` of `symbol`, the type spelled `spelling` after the dialect's mark

### function_definition

```mach
pub fun function_definition(s: *Sink, symbol: View, class: u64)
```

the coff definition that types `symbol` of storage class `class` a function

### common

```mach
pub fun common(s: *Sink, symbol: View, size: u64, align: u64)
```

the `.comm` of `symbol`, of `size` bytes, its alignment as the dialect's operand states it

### elf_section

```mach
pub fun elf_section(s: *Sink, e: *Elf)
```

the `.section` line of the elf grammar stating `e`

### release

```mach
pub fun release(s: *Sink, r: *masc.build.state.Release)
```

the directive that states the system and versions `r` of the object: mach-o's `.macosx_version_min` for its older
command, else `.build_version`

### copy

```mach
pub fun copy(s: *Sink, signature: View) bool
```

the `.copy name, identity` a copy signed `signature` is stated by

| Parameter | |
| :--- | :--- |
| **returns** | whether the signature is a copy's, stating a name and an identity |

### bridge_section

```mach
pub fun bridge_section(s: *Sink, name: str)
```

the section the dialect states bridges in, `name`, entered

### bridge

```mach
pub fun bridge(s: *Sink, served: View, thunk: View, datum: str, code: u32)
```

one bridge: the index of the symbol it serves, that of its thunk, and the type word `code` of its role in the
dialect's four-byte data directive `datum`

