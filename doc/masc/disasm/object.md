[masc](../README.md) / [disasm](README.md) / **object**

# masc.disasm.object

Source: [`src/disasm/object.mach`](../../../src/disasm/object.mach)

Uses types from [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`by_place`](#by_place) | labels ordered by section, offset and handle |
| [`by_mark`](#by_mark) | mapping symbols ordered by section and offset |
| [`stems`](#stems) | whether `name` starts with `stem`, and with `exact` is it |
| [`mapping_symbol`](#mapping_symbol) | whether symbol `sym` of the object is a mapping symbol, which the text never states |
| [`is_mapping`](#is_mapping) | whether symbol `sym` of object `o` is one of the mapping symbols `m`: a placed local of no type named by the code stem, followed by anything when the code mark names the view, or by the data stem |
| [`marks_code`](#marks_code) | whether `name` is spelled as a code mark: the code stem, followed by anything when the code mark names the view |
| [`by_site`](#by_site) | relocation sites ordered by section, offset and the relocation |
| [`by_kind`](#by_kind) | the set's fixup kinds ordered by the format's kind they are bound to, then by their own number |
| [`section_of`](#section_of) | section `i` of the object |
| [`symbol_of`](#symbol_of) | symbol `i` of the object |
| [`reloc_of`](#reloc_of) | the relocation at `site` |
| [`name_of`](#name_of) | the object's name `id` |
| [`symbol_name`](#symbol_name) | the name the text states symbol `i` by, empty for one it states by an anchor |
| [`contents`](#contents) | the bytes section `i` holds, as the builder encodes them once `clear_fields` has made them |
| [`clear_fields`](#clear_fields) | every section's bytes copied with the field of each relocation whose row holds its addend in the bytes cleared, as the builder encodes a relocated field before the format writes the addend into it, so a field reads back as the builder writes it whatever addend the relocation states |
| [`size_of`](#size_of) | the size of section `i`, its zero fill or its bytes |
| [`is_kind`](#is_kind) | whether a symbol of kind `k` has any of `caps` |
| [`named`](#named) | the spelling of handle `id`: an object symbol's name, or an anchor's stem and number |
| [`resolved`](#resolved) | a name the statement being verified prints, resolved to its handle |
| [`anchor_at`](#anchor_at) | the anchor at `offset` of section `section`, a binary search of the anchors |
| [`first_site`](#first_site) | the first relocation at or past `offset` of section `section`, by its index among the sites, a binary search |
| [`grows`](#grows) | whether the assembler grows the instruction at `at` of section `section` by itself to the length the object holds it in when its text names place `to`, false for one it leaves shorter, that is none of the branches, which are searched in place order, or whose text names another place than it was laid out by, as one whose relocation `.reloc` states |
| [`anchored`](#anchored) | the place a reference to a section symbol plus `addend` is anchored at: the addend's own offset when it lies in the section, else the section's start |
| [`aim`](#aim) | what relocation `r` refers to as the text names it, none for a marker |

---

## Functions

### by_place

```mach
pub fun by_place(x: *Label, y: *Label) i64
```

labels ordered by section, offset and handle

### by_mark

```mach
pub fun by_mark(x: *Mapped, y: *Mapped) i64
```

mapping symbols ordered by section and offset

### stems

```mach
pub fun stems(name: View, stem: str, exact: bool) bool
```

whether `name` starts with `stem`, and with `exact` is it

### mapping_symbol

```mach
pub fun mapping_symbol(d: *Disasm, sym: *mink.model.object.Symbol) bool
```

whether symbol `sym` of the object is a mapping symbol, which the text never states

### is_mapping

```mach
pub fun is_mapping(m: *mink.format.pair.Mapping, o: *mink.model.object.Object, sym: *mink.model.object.Symbol) bool
```

whether symbol `sym` of object `o` is one of the mapping symbols `m`: a placed local of no type named by the code stem,
followed by anything when the code mark names the view, or by the data stem

### marks_code

```mach
pub fun marks_code(d: *Disasm, name: View) bool
```

whether `name` is spelled as a code mark: the code stem, followed by anything when the code mark names the view

### by_site

```mach
pub fun by_site(x: *Site, y: *Site) i64
```

relocation sites ordered by section, offset and the relocation

### by_kind

```mach
pub fun by_kind(x: *Bound, y: *Bound) i64
```

the set's fixup kinds ordered by the format's kind they are bound to, then by their own number

### section_of

```mach
pub fun section_of(d: *Disasm, i: u32) *mink.model.object.Section
```

section `i` of the object

### symbol_of

```mach
pub fun symbol_of(d: *Disasm, i: u32) *mink.model.object.Symbol
```

symbol `i` of the object

### reloc_of

```mach
pub fun reloc_of(d: *Disasm, site: *Site) *mink.model.object.Reloc
```

the relocation at `site`

### name_of

```mach
pub fun name_of(d: *Disasm, id: mink.base.table.Id[mink.base.intern.Name]) View
```

the object's name `id`

### symbol_name

```mach
pub fun symbol_name(d: *Disasm, i: u32) View
```

the name the text states symbol `i` by, empty for one it states by an anchor

### contents

```mach
pub fun contents(d: *Disasm, i: u32) mink.base.store.Bytes
```

the bytes section `i` holds, as the builder encodes them once `clear_fields` has made them

### clear_fields

```mach
pub fun clear_fields(d: *Disasm) err[mink.base.fail.Fail]
```

every section's bytes copied with the field of each relocation whose row holds its addend in the bytes cleared, as
the builder encodes a relocated field before the format writes the addend into it, so a field reads back as the
builder writes it whatever addend the relocation states. a relocation of no row leaves its bytes as they are

### size_of

```mach
pub fun size_of(d: *Disasm, i: u32) u64
```

the size of section `i`, its zero fill or its bytes

### is_kind

```mach
pub fun is_kind(k: *mink.model.symbol.Kind, caps: mink.model.symbol.Caps) bool
```

whether a symbol of kind `k` has any of `caps`

### named

```mach
pub fun named(context: ptr, id: u32) View
```

the spelling of handle `id`: an object symbol's name, or an anchor's stem and number

### resolved

```mach
pub fun resolved(context: ptr, name: View, spelling: masc.core.syntax.Spelling) res[masc.core.syntax.Resolved, str]
```

a name the statement being verified prints, resolved to its handle. a bare `.` or numbered label's reference is no
name it prints, which spells such a name in quotes

### anchor_at

```mach
pub fun anchor_at(d: *Disasm, section: u32, offset: u64) opt[u32]
```

the anchor at `offset` of section `section`, a binary search of the anchors

### first_site

```mach
pub fun first_site(d: *Disasm, section: u32, offset: u64) usize
```

the first relocation at or past `offset` of section `section`, by its index among the sites, a binary search

### grows

```mach
pub fun grows(d: *Disasm, section: u32, at: u64, to: i64) bool
```

whether the assembler grows the instruction at `at` of section `section` by itself to the length the object holds it
in when its text names place `to`, false for one it leaves shorter, that is none of the branches, which are searched
in place order, or whose text names another place than it was laid out by, as one whose relocation `.reloc` states

### anchored

```mach
pub fun anchored(d: *Disasm, section: u32, addend: i64) u64
```

the place a reference to a section symbol plus `addend` is anchored at: the addend's own offset when it lies in the
section, else the section's start

### aim

```mach
pub fun aim(d: *Disasm, r: *mink.model.object.Reloc, site: *Site) res[opt[Aimed], mink.base.fail.Fail]
```

what relocation `r` refers to as the text names it, none for a marker. a placed symbol the record does not name is told by
the anchor at its place, a label the object holds no symbol for

