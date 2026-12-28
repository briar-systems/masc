[masc](../README.md) / [disasm](README.md) / **sections**

# masc.disasm.sections

the sections of a disassembly: their names, headers, markers and warnings

Source: [`src/disasm/sections.mach`](../../../src/disasm/sections.mach)

| Functions | |
| :--- | :--- |
| [`listed_name`](#listed_name) | the name section `i` reads back with: its own, or the spelling of the directive that enters a nameless one by its kind, else the name the object format gives its kind, none for a nameless section of a kind the format has no name for |
| [`group_of`](#group_of) | the signature of the comdat group section `i` is in, none for a section in none or kept with a leader, as a coff associative selection keeps it, which states its leader in place of a signature |
| [`owner_of`](#owner_of) | the index of the section section `i` is ordered after, none for a section of no link order |
| [`selected`](#selected) | whether section `i` is collected whole where the dialect states one so only by its leader's selection, as coff, whose sections in no group and under no selection a link always keeps: a section in no group and of no owner, whose own symbol leads no selection |
| [`anchors_owner`](#anchors_owner) | whether section `i` names its owner, the section it is ordered after, by an anchor at the owner's start |
| [`header`](#header) | the `.section` that opens section `i`, or the directive that enters a nameless one by its kind, and its alignment |
| [`marked_at`](#marked_at) | whether section `i` holds code at `at`: as the mapping symbol at or before it marks it, the mapping symbols at `at` read, else `code` as it stands |
| [`next_mark`](#next_mark) | the offset of the next mapping symbol of `section` before `none`, `none` when it has no more |
| [`cts_at`](#cts_at) | the `.ct_end` of each constant-time range of section `section` that ends at `at`, or with `begins` the `.ct_begin` of each that starts there |
| [`next_ct`](#next_ct) | the nearest start or end of a constant-time range of section `section` past `at`, `none` for none before it |
| [`unwritten_directive`](#unwritten_directive) | whether the text states nothing of the link directive `w`, as a library to link or an export, which only a warning has a section for |
| [`warnings`](#warnings) | each warning the object hands the link, as the section elf states it by, named for its symbol, its text and a zero byte |

---

## Functions

### listed_name

```mach
pub fun listed_name(d: *Disasm, i: u32) opt[View]
```

the name section `i` reads back with: its own, or the spelling of the directive that enters a nameless one by its
kind, else the name the object format gives its kind, none for a nameless section of a kind the format has no name for

### group_of

```mach
pub fun group_of(d: *Disasm, i: u32) opt[View]
```

the signature of the comdat group section `i` is in, none for a section in none or kept with a leader, as a coff
associative selection keeps it, which states its leader in place of a signature

### owner_of

```mach
pub fun owner_of(d: *Disasm, i: u32) opt[u32]
```

the index of the section section `i` is ordered after, none for a section of no link order

### selected

```mach
pub fun selected(d: *Disasm, i: u32) bool
```

whether section `i` is collected whole where the dialect states one so only by its leader's selection, as coff, whose
sections in no group and under no selection a link always keeps: a section in no group and of no owner, whose own
symbol leads no selection

### anchors_owner

```mach
pub fun anchors_owner(d: *Disasm, i: u32) bool
```

whether section `i` names its owner, the section it is ordered after, by an anchor at the owner's start

### header

```mach
pub fun header(d: *Disasm, i: u32) err[mink.base.fail.Fail]
```

the `.section` that opens section `i`, or the directive that enters a nameless one by its kind, and its alignment. a
section in a comdat group states the group's signature after its type, a section ordered after another names that
one, its owner, after its type by the owner's own name or the anchor at its start, a section collected whole where
only a selection states so names its leader, one whose own symbol leads its selection states the selection alone, and
any other after the first of its name in its group and of its owner is
opened apart by the dialect's next unique number

### marked_at

```mach
pub fun marked_at(d: *Disasm, i: u32, at: u64, code: bool) bool
```

whether section `i` holds code at `at`: as the mapping symbol at or before it marks it, the mapping symbols at `at`
read, else `code` as it stands

### next_mark

```mach
pub fun next_mark(d: *Disasm, section: u32, none: u64) u64
```

the offset of the next mapping symbol of `section` before `none`, `none` when it has no more

### cts_at

```mach
pub fun cts_at(d: *Disasm, section: u32, at: u64, begins: bool)
```

the `.ct_end` of each constant-time range of section `section` that ends at `at`, or with `begins` the `.ct_begin`
of each that starts there

### next_ct

```mach
pub fun next_ct(d: *Disasm, section: u32, at: u64, none: u64) u64
```

the nearest start or end of a constant-time range of section `section` past `at`, `none` for none before it

### unwritten_directive

```mach
pub fun unwritten_directive(w: *mink.model.object.Directive) bool
```

whether the text states nothing of the link directive `w`, as a library to link or an export, which only a warning has a
section for

### warnings

```mach
pub fun warnings(d: *Disasm) err[mink.base.fail.Fail]
```

each warning the object hands the link, as the section elf states it by, named for its symbol, its text and a zero
byte. a second one about a symbol is opened apart from the first

