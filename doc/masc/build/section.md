[masc](../README.md) / [build](README.md) / **section**

# masc.build.section

the builder's sections: opening, grouping, ordering and switching them, and the cursor each keeps

Source: [`src/build/section.mach`](../../../src/build/section.mach)

| Functions | |
| :--- | :--- |
| [`raising`](#raising) | the section the format holds the traits in that the current section is, none for another |
| [`make`](#make) | a new section, which is current once switched to |
| [`cuts`](#cuts) | whether the format's files are cut at their symbols (`contract.Cut.symbols`), so an item a linker keeps or drops is an atom of a section its kind's items share rather than a section of its own |
| [`begin_item`](#begin_item) | the next label placed in section `s` starts an item, a symbol of the object, local when it is none, so the format names the item by it: a coff comdat by its leader, and where the format's files are cut at their symbols the atom a linker keeps or drops apart from what precedes it, as a jump table placed after another item's data |
| [`join`](#join) | section `s` put in the comdat group of signature `signature`, the group of each section of that signature, which keeps any one copy of it across the objects linked (mink's `group.ANY`) |
| [`join_by`](#join_by) | section `s` put in the comdat group of signature `signature`, which keeps a copy by `rule`, as coff's selections state one, every section of the signature's group stating the same rule |
| [`select`](#select) | section `s` put under the comdat selection of `rule` that only its own symbol leads, as mingw compilers write `.pdata$name` and `.xdata$name`: it is in no group, since the selection names no copy, and the object states the selection as a fact of the format (`dialect.Lone`) |
| [`lone_rule`](#lone_rule) | the rule of the selection section `s`'s own symbol leads (`select`), nil for a section under none |
| [`split_by_symbols`](#split_by_symbols) | every section cut at its symbols, as mach-o's `.subsections_via_symbols` cuts the whole file (mach-o/loader.h, MH_SUBSECTIONS_VIA_SYMBOLS): each one loaded whole is split, and unwind records and what only describes code keep their own disposition, as mink's mach-o reader reads them |
| [`copy`](#copy) | a section holding part of the copy of the merged definition `name` of identity `identity` (mink.model.merged), of the kind and flags `spec` states, for the caller to switch to |
| [`copy_at`](#copy_at) | the copy of the merged definition `name` of identity `identity` continued from section `s`, as a source states it where it stands: on a format whose copies are groups, a section of its own of `s`'s kind as `copy` opens one, and on one whose copies are atoms, `s` itself, made a section copies are atoms of, the next label placed in it starting an atom of the copy |
| [`replaceable`](#replaceable) | the section a replaceable definition of the kind `spec` states is placed in where the dialect holds copies as atoms: the one its copies are atoms of, which the format coalesces by symbol, as mach-o supports a weak definition only in a coalesced section (mach-o/nlist.h, N_WEAK_DEF) |
| [`order`](#order) | section `s` ordered after section `owner` when linked, as an elf link-order section is ordered after the section it names (mink's `Section.owner`) |
| [`associate`](#associate) | section `s` kept with section `leader` when linked, as a coff associative selection keeps a section with the leader it names: the object puts it in an associative group of its own whose leader is `leader`, and orders it after `leader` (mink's `Group.leader` and `Section.owner`) |
| [`associated`](#associated) | whether section `s` is kept with the section it is ordered after, by `associate` |
| [`placed_in`](#placed_in) | the section the label named `name` is placed in, none for a name no label placed so far has |
| [`owner_of`](#owner_of) | the section `s` is ordered after, none for a section of no link order |
| [`holds_copies`](#holds_copies) | whether section `s` is the one of its kind that copies of merged definitions are atoms of (`copy`), where the dialect holds copies so |
| [`group_of`](#group_of) | the signature of the comdat group section `s` is in, none for a section in none |
| [`group_rule`](#group_rule) | the rule the comdat group section `s` is in keeps a copy by, the associative rule for a section `associate` keeps, the rule of the selection its own symbol leads for one `select` puts under it, nil for a section under none |
| [`section_named`](#section_named) | the first section opened with the name `name` and not apart, none when no section is |
| [`matches`](#matches) | whether section `s` was opened as `spec` states, its name aside |
| [`current`](#current) | the current section, none before one is switched to, STARTING while it is the starting section not yet opened |
| [`begin`](#begin) | the section emission goes to until another is switched to, the one an assembly starts in, as `.text` on elf |
| [`switch`](#switch) | make `s` the current section, its cursor where it was left |
| [`leave`](#leave) | no section left current, so nothing is written or placed until one is switched to, as while a source states what is no section of the object |
| [`cursor_open`](#cursor_open) | the current section's index when `at_cursor` answers it with nothing to open or refuse, none otherwise |
| [`at_cursor`](#at_cursor) | the current section's index, refused before one is switched to |
| [`here`](#here) | the current section, refused before one is switched to |

---

## Functions

### raising

```mach
pub fun raising(b: *Builder) opt[*Raised]
```

the section the format holds the traits in that the current section is, none for another

### make

```mach
pub fun make(b: *Builder, spec: Spec) res[Section, Refusal]
```

a new section, which is current once switched to. one opened apart is a section of its own each time. a section the
format holds the traits in, as elf's `.note.gnu.property`, is no section of the object: its data is raised into the
object's traits at finish (`raise_all`), so it takes data alone and is one section however often it is opened, and
one opened apart is refused. a nameless one is written by the format's row for its key, so it takes the key and the
flags that row reads back with, and two opens the format spells alike, by its name, flags and entry size, in no
group and after no section, neither apart, are one section (`spelled_alike`), as coff writes relro data and
read-only data both as `.rdata` and mach-o writes a key it merges in no section as `__const`. the section takes the
largest alignment asked of it, and each contribution keeps its own by the alignment placed before it

### cuts

```mach
pub fun cuts(b: *Builder) bool
```

whether the format's files are cut at their symbols (`contract.Cut.symbols`), so an item a linker keeps or drops is
an atom of a section its kind's items share rather than a section of its own

### begin_item

```mach
pub fun begin_item(b: *Builder, s: Section) err[Refusal]
```

the next label placed in section `s` starts an item, a symbol of the object, local when it is none, so the format
names the item by it: a coff comdat by its leader, and where the format's files are cut at their symbols the atom a
linker keeps or drops apart from what precedes it, as a jump table placed after another item's data

### join

```mach
pub fun join(b: *Builder, s: Section, signature: View) err[Refusal]
```

section `s` put in the comdat group of signature `signature`, the group of each section of that signature, which keeps
any one copy of it across the objects linked (mink's `group.ANY`). the object names the group by the signature's
name, which a symbol of that name stands for, or which the format writes as a symbol of its own when the object holds
none, as assemblers sign a group no label exposes. a section joins one group at most

### join_by

```mach
pub fun join_by(b: *Builder, s: Section, signature: View, rule: *mink.model.group.Rule) err[Refusal]
```

section `s` put in the comdat group of signature `signature`, which keeps a copy by `rule`, as coff's selections
state one, every section of the signature's group stating the same rule. a rule that names a leader section, as
coff's associative selection does, is `associate`'s, and refused here

### select

```mach
pub fun select(b: *Builder, s: Section, rule: *mink.model.group.Rule) err[Refusal]
```

section `s` put under the comdat selection of `rule` that only its own symbol leads, as mingw compilers write
`.pdata$name` and `.xdata$name`: it is in no group, since the selection names no copy, and the object states the
selection as a fact of the format (`dialect.Lone`). refused for a section the format needs a symbol to lead or whose
disposition is not the one the format reads back, and for one in a group or ordered after another. no symbol of the
object may be placed in it, as it would lead the selection instead, which finishing refuses

### lone_rule

```mach
pub fun lone_rule(b: *Builder, s: Section) *mink.model.group.Rule
```

the rule of the selection section `s`'s own symbol leads (`select`), nil for a section under none

### split_by_symbols

```mach
pub fun split_by_symbols(b: *Builder) err[Refusal]
```

every section cut at its symbols, as mach-o's `.subsections_via_symbols` cuts the whole file
(mach-o/loader.h, MH_SUBSECTIONS_VIA_SYMBOLS): each one loaded whole is split, and unwind records and what only
describes code keep their own disposition, as mink's mach-o reader reads them. refused where the format's files are
not cut at their symbols (`contract.Cut.symbols`), as no other format cuts a file so

### copy

```mach
pub fun copy(b: *Builder, spec: Spec, name: View, identity: u64) res[Section, Refusal]
```

a section holding part of the copy of the merged definition `name` of identity `identity` (mink.model.merged), of
the kind and flags `spec` states, for the caller to switch to. on a format whose copies are groups, a section of its
own in the group the copy signature signs, one for each call, so a copy's code and its tables are sections of one
group. on one whose copies are atoms, the one section of its holdings the dialect names for copies, cut at each
symbol, the next label placed in it starting an atom of the copy, made a symbol of its own when it is none, so a
copy's tables are atoms of it as its code is

### copy_at

```mach
pub fun copy_at(b: *Builder, s: Section, name: View, identity: u64) res[Section, Refusal]
```

the copy of the merged definition `name` of identity `identity` continued from section `s`, as a source states it
where it stands: on a format whose copies are groups, a section of its own of `s`'s kind as `copy` opens one, and on
one whose copies are atoms, `s` itself, made a section copies are atoms of, the next label placed in it starting an
atom of the copy

### replaceable

```mach
pub fun replaceable(b: *Builder, spec: Spec) res[opt[Section], Refusal]
```

the section a replaceable definition of the kind `spec` states is placed in where the dialect holds copies as
atoms: the one its copies are atoms of, which the format coalesces by symbol, as mach-o supports a weak definition
only in a coalesced section (mach-o/nlist.h, N_WEAK_DEF). none where the dialect holds copies otherwise, the
definition placed as any other

### order

```mach
pub fun order(b: *Builder, s: Section, owner: Section) err[Refusal]
```

section `s` ordered after section `owner` when linked, as an elf link-order section is ordered after the section it
names (mink's `Section.owner`). a section takes one order at most, and a section the format holds the traits in is
neither ordered nor an owner, since the object holds no section for it

### associate

```mach
pub fun associate(b: *Builder, s: Section, leader: Section) err[Refusal]
```

section `s` kept with section `leader` when linked, as a coff associative selection keeps a section with the leader
it names: the object puts it in an associative group of its own whose leader is `leader`, and orders it after
`leader` (mink's `Group.leader` and `Section.owner`). a section takes one group or order at most, and a section the
format holds the traits in is neither kept nor a leader, since the object holds no section for it

### associated

```mach
pub fun associated(b: *Builder, s: Section) bool
```

whether section `s` is kept with the section it is ordered after, by `associate`

### placed_in

```mach
pub fun placed_in(b: *Builder, name: View) opt[Section]
```

the section the label named `name` is placed in, none for a name no label placed so far has

### owner_of

```mach
pub fun owner_of(b: *Builder, s: Section) opt[Section]
```

the section `s` is ordered after, none for a section of no link order

### holds_copies

```mach
pub fun holds_copies(b: *Builder, s: Section) bool
```

whether section `s` is the one of its kind that copies of merged definitions are atoms of (`copy`), where the
dialect holds copies so

### group_of

```mach
pub fun group_of(b: *Builder, s: Section) opt[View]
```

the signature of the comdat group section `s` is in, none for a section in none

### group_rule

```mach
pub fun group_rule(b: *Builder, s: Section) *mink.model.group.Rule
```

the rule the comdat group section `s` is in keeps a copy by, the associative rule for a section `associate` keeps,
the rule of the selection its own symbol leads for one `select` puts under it, nil for a section under none

### section_named

```mach
pub fun section_named(b: *Builder, name: View) opt[Section]
```

the first section opened with the name `name` and not apart, none when no section is. a nameless section has none

### matches

```mach
pub fun matches(b: *Builder, s: Section, spec: *Spec) bool
```

whether section `s` was opened as `spec` states, its name aside

### current

```mach
pub fun current(b: *Builder) opt[Section]
```

the current section, none before one is switched to, STARTING while it is the starting section not yet opened

### begin

```mach
pub fun begin(b: *Builder, spec: Spec) err[Refusal]
```

the section emission goes to until another is switched to, the one an assembly starts in, as `.text` on elf. it is opened as `make` opens `spec` only when something is written to it or a label is placed in it, or
when a section of its name is opened, so a source that writes nothing before its first `.section` holds no empty one.
until then its handle is STARTING, which `switch` takes

### switch

```mach
pub fun switch(b: *Builder, s: Section) err[Refusal]
```

make `s` the current section, its cursor where it was left. STARTING is the starting section, opened or not

### leave

```mach
pub fun leave(b: *Builder) err[Refusal]
```

no section left current, so nothing is written or placed until one is switched to, as while a source states what is
no section of the object

### cursor_open

```mach
pub fun cursor_open(b: *Builder) opt[usize]
```

the current section's index when `at_cursor` answers it with nothing to open or refuse, none otherwise

### at_cursor

```mach
pub fun at_cursor(b: *Builder) res[usize, Refusal]
```

the current section's index, refused before one is switched to. the starting section is opened here, as this is what
writing to it or placing a label in it asks first

### here

```mach
pub fun here(b: *Builder) res[*Area, Refusal]
```

the current section, refused before one is switched to

