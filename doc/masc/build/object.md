[masc](../README.md) / [build](README.md) / **object**

# masc.build.object

mink's neutral object made from a settled builder: its sections, symbols, relocations, groups, frames and ranges

Source: [`src/build/object.mach`](../../../src/build/object.mach)

| Functions | |
| :--- | :--- |
| [`record_cts`](#record_cts) | every constant-time range marked on `o`, at the offsets the layout placed its statements at |
| [`record_bridges`](#record_bridges) | every bridge stated on `o` as mink's bridges, each label the symbol at its own place: an exposed label's own, else a local one `local_symbol` keeps for it, as a bridge names a symbol by its index with no offset to add |
| [`record_frames`](#record_frames) | every frame stated handed to `o` as mink's frame records, its rules at the offsets the layout placed their statements at, an epilogue's span likewise, an expression's bytes owned by `o`, which outlives the builder |
| [`checked_labels`](#checked_labels) | every label checked against the layout, and each symbol's size measured: common storage is exposed, an exposed equate reaches a place or a number, an alternate entry is at a place, a fallback is exposed and stands in by a symbol of the object, no exposed one is placed in a section whose own symbol leads its selection, and a measured size spans two labels of one section in order |
| [`build_object`](#build_object) | the sections, symbols and relocations of the encoded builder added to `o` |
| [`map_sections`](#map_sections) | the mapping symbols of every section: a code mark where code starts, at a section's start, after data, or under a view whose code mark is another, and a data mark where data starts, as `$x` and `$d` (aaelf64 and the risc-v psabi, "Mapping Symbols") |

---

## Functions

### record_cts

```mach
pub fun record_cts(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every constant-time range marked on `o`, at the offsets the layout placed its statements at

### record_bridges

```mach
pub fun record_bridges(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every bridge stated on `o` as mink's bridges, each label the symbol at its own place: an exposed label's own, else a
local one `local_symbol` keeps for it, as a bridge names a symbol by its index with no offset to add

### record_frames

```mach
pub fun record_frames(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every frame stated handed to `o` as mink's frame records, its rules at the offsets the layout placed their statements
at, an epilogue's span likewise, an expression's bytes owned by `o`, which outlives the builder

### checked_labels

```mach
pub fun checked_labels(b: *Builder) err[Refusal]
```

every label checked against the layout, and each symbol's size measured: common storage is exposed, an exposed
equate reaches a place or a number, an alternate entry is at a place, a fallback is exposed and stands in by a symbol of the object, no exposed one is
placed in a section whose own symbol leads its selection, and a measured size spans two labels of one section in order

### build_object

```mach
pub fun build_object(b: *Builder, o: *mink.model.object.Object) err[mink.base.fail.Fail]
```

the sections, symbols and relocations of the encoded builder added to `o`

### map_sections

```mach
pub fun map_sections(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

the mapping symbols of every section: a code mark where code starts, at a section's start, after data, or under a
view whose code mark is another, and a data mark where data starts, as `$x` and `$d` (aaelf64 and the risc-v psabi,
"Mapping Symbols"). an alignment starts neither, so its padding
reads as what came before it, and a section holding only labels holds no mark

