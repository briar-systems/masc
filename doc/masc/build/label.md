[masc](../README.md) / [build](README.md) / **label**

# masc.build.label

labels: naming, stemming, defining, exposing and equating them, and the relocations a source states by hand

Source: [`src/build/label.mach`](../../../src/build/label.mach)

Uses types from [`masc.core.operand`](../core/operand.md), [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`label_count`](#label_count) | how many labels the builder has made, named or not |
| [`spells`](#spells) | whether a label is named exactly `name`, by the interner's lookup |
| [`spoken_of`](#spoken_of) | the dialect of format `f` for `a`, nil for none |
| [`anonymous`](#anonymous) | a new label with no name, local until exposed, spelled in the object, when it is a symbol, by the dialect's temporary stem and a number, as `.Ltmp0` on elf and `Ltmp0` on mach-o, numbered as `stemmed` numbers |
| [`stemmed`](#stemmed) | a new label with no name of its own, spelled in the object as `stem` and a number, as risc-v's `.Lpcrel_hi0`: the next number for the stem that no named label spells, in the order such labels are placed |
| [`stem_spelling`](#stem_spelling) | `stem` and `n` in decimal written into `out`, how many bytes |
| [`stem_for`](#stem_for) | the stem label `m` is spelled by in the object when it has no name of its own: the one it was made with, else the dialect's temporary stem, or the anonymous stem of the set's established syntax for a format with no dialect, nil for a named label |
| [`number_stems`](#number_stems) | every label with no name of its own numbered after its stem: each the next number of its stem that no named label spells, in place order, by section, then statement, then the order made, and then the labels never placed in the order made |
| [`position`](#position) | a new label placed at the cursor of the current section, which is how a fact is attached to a place: the label is the place, and once the layout is settled `place_of` states where it finally lies, after relaxation and compression |
| [`next_position`](#next_position) | a new label for the start of the next instruction or data emitted into the current section, which is where a fact about it belongs: alignment between is not part of it |
| [`bind_waiting`](#bind_waiting) | the places waiting in section `s` placed at fragment `at` |
| [`settle_waiting`](#settle_waiting) | the places still waiting settled: those allowed to end the section are placed at its end, and one that is not is refused |
| [`writer`](#writer) | `w` added to what states records on the object, run by each `finish` |
| [`source`](#source) | a source file the object names, stated as a local symbol of the source kind, as an ELF `STT_FILE` symbol |
| [`label`](#label) | the label named `name`, made local when it is new |
| [`label_bytes`](#label_bytes) | the label named by the `n` bytes at `p`, made local when it is new |
| [`label_of`](#label_of) | the label named by `id`, a name of the builder's object, made local when it is new, as a caller that interned the name in the object (`init_named`, `output`) hands the builder its handle |
| [`private_label`](#private_label) | whether `l` is spelled in the object in the private spelling of the builder's dialect, as elf's `.L`, which no assembler makes a local symbol of, so it is a symbol only with a binding other objects see |
| [`expose`](#expose) | make `l` a symbol of the object, or restate how it is one |
| [`describe`](#describe) | label `l`, which is no symbol of its own, stated to name a `kind` of size `size`, as `.type` and `.size` state of a label in the private spelling |
| [`enter`](#enter) | `l`, not yet placed or given a value, stated an alternate entry: its symbol starts no atom where the format's files are cut at their symbols and names a further entry into the one it lies in, as mach-o's `.alt_entry` |
| [`entered`](#entered) | whether `l` is stated an alternate entry (`enter`), false for a label of another builder |
| [`retain`](#retain) | `l` stated a symbol a link keeps though nothing reaches it, and all of its atom with it, as mach-o's `.no_dead_strip` |
| [`retained`](#retained) | whether `l` is stated a symbol a link keeps unreferenced (`retain`), false for a label of another builder |
| [`mark_symbol`](#mark_symbol) | `l` marked as the directive of `k` states (`dialect.Marking`), a row of the builder's dialect, as mach-o's `.weak_def_can_be_hidden` |
| [`marks`](#marks) | the bits `l` is marked by (`mark_symbol`), 0 for none and for a label of another builder |
| [`define`](#define) | place `l` at the cursor of the current section |
| [`placed_here`](#placed_here) | the label placed last when it is at the cursor of the current section, nothing written after it, as a function's label is where `.cfi_startproc` begins its frame |
| [`copy_started`](#copy_started) | the copy signature of the copy `l` starts an atom of, where the dialect holds copies as atoms (`section.copy`), none for a label that starts none |
| [`starts_atom_of_copy`](#starts_atom_of_copy) | whether `l` starts an atom of a copy, where the dialect holds copies as atoms (`section.copy`) |
| [`bound`](#bound) | whether `l` is placed or given a value, false for operand.NO_SYMBOL or a handle past the builder's labels |
| [`absolute`](#absolute) | `l` made the number `value`, as `.set` makes a symbol of a constant |
| [`common`](#common) | `l` made common storage of `size` bytes at a boundary of `align`, a power of two, which the linker allocates |
| [`equate`](#equate) | `l` made to stand for `target` plus `addend`, wherever `target` comes to be |
| [`fall_back`](#fall_back) | `l` made a weak external that `target` defines when the link defines it no other way, searched for as `search` states |
| [`line_table`](#line_table) | `l` made the start of the line table the object's format writes its line records to, as a DWARF unit names its table |
| [`names_lines`](#names_lines) | whether `l` is the line table (`line_table`), false for operand.NO_SYMBOL or a handle past the builder's labels |
| [`bridge`](#bridge) | `thunk` stated as the thunk that bridges `symbol` as `role`, as an arm64ec entry thunk bridges the function it enters |
| [`bridge_count`](#bridge_count) | how many bridges the builder was given |
| [`bridge_at`](#bridge_at) | the `k`-th bridge, in the order given |
| [`weaken`](#weaken) | every exposed weak label with no value of its own, none common, made a weak external with its definition moved by `weak_default` when the dialect states a search for a bare weak symbol, each as it was kept in `moved` |
| [`unweaken`](#unweaken) | the labels `weaken` moved put back as they were |
| [`relocate`](#relocate) | the relocation `d` stated by itself in the current section |
| [`mark`](#mark) | a relocation of the set's fixup kind `fixup` at the cursor of the current section, naming `target`, as aarch64's `.tlsdesccall` marks the blr after it: a marker no bits hold, at the cursor, before any alignment between, and kept as `relocate` keeps one stated by itself, so one past every byte of its section is refused |
| [`direct_count`](#direct_count) | how many relocations were stated by themselves (`relocate`) |
| [`direct_at`](#direct_at) | the `k`-th relocation stated by itself, its section the one it was stated in |
| [`relocation_name`](#relocation_name) | the name relocation kind `kind` is stated by for the object's format and the architecture, the one `relocation_named` reads, none for a kind the format maps no row to |
| [`relocation_named`](#relocation_named) | the relocation kind stated by `name` for the object's format and the architecture (`kind_named`), none when it states none |
| [`kind_name`](#kind_name) | the name `kind` is stated by under the relocation rows `l`: the format's, as elf's `R_RISCV_32`, where it reads back to the kind, and mink's own where it does not, as for a mach-o section offset, `secrel32`, which no record states, and for one of the widths mach-o's `ARM64_RELOC_UNSIGNED` names |
| [`kind_named`](#kind_named) | the kind `name` states under the relocation rows `l`: the first the format names so, in order of its codes, else the one mink names so that a row writes, none when neither is |

---

## Functions

### label_count

```mach
pub fun label_count(b: *Builder) usize
```

how many labels the builder has made, named or not

### spells

```mach
pub fun spells(b: *Builder, name: View) bool
```

whether a label is named exactly `name`, by the interner's lookup

### spoken_of

```mach
pub fun spoken_of(f: *mink.catalog.format.Format, a: *mink.catalog.arch.Arch) *masc.format.dialect.Dialect
```

the dialect of format `f` for `a`, nil for none

### anonymous

```mach
pub fun anonymous(b: *Builder) res[Label, Refusal]
```

a new label with no name, local until exposed, spelled in the object, when it is a symbol, by the dialect's temporary
stem and a number, as `.Ltmp0` on elf and `Ltmp0` on mach-o, numbered as `stemmed` numbers

### stemmed

```mach
pub fun stemmed(b: *Builder, stem: str) res[Label, Refusal]
```

a new label with no name of its own, spelled in the object as `stem` and a number, as risc-v's `.Lpcrel_hi0`: the next
number for the stem that no named label spells, in the order such labels are placed

### stem_spelling

```mach
pub fun stem_spelling(stem: str, n: u32, out: *u8) usize
```

`stem` and `n` in decimal written into `out`, how many bytes

### stem_for

```mach
pub fun stem_for(b: *Builder, m: *Mark) str
```

the stem label `m` is spelled by in the object when it has no name of its own: the one it was made with, else the
dialect's temporary stem, or the anonymous stem of the set's established syntax for a format with no dialect, nil for
a named label

### number_stems

```mach
pub fun number_stems(b: *Builder) err[Refusal]
```

every label with no name of its own numbered after its stem: each the next number of its stem that no named label
spells, in place order, by section, then statement, then the order made, and then the labels never placed in the
order made. a text that lists the labels in place order, naming some and leaving others to the assembler, so reads
back to the same numbers

### position

```mach
pub fun position(b: *Builder) res[Label, Refusal]
```

a new label placed at the cursor of the current section, which is how a fact is attached to a place: the label is
the place, and once the layout is settled `place_of` states where it finally lies, after relaxation and compression

### next_position

```mach
pub fun next_position(b: *Builder, end: bool) res[Label, Refusal]
```

a new label for the start of the next instruction or data emitted into the current section, which is where a fact about
it belongs: alignment between is not part of it. with `end` set, a section that gets neither after it places the label
at its end, and without it the layout refuses

### bind_waiting

```mach
pub fun bind_waiting(b: *Builder, s: u32, at: u32)
```

the places waiting in section `s` placed at fragment `at`

### settle_waiting

```mach
pub fun settle_waiting(b: *Builder) err[Refusal]
```

the places still waiting settled: those allowed to end the section are placed at its end, and one that is not is refused.
they keep waiting, so a layout that is not the last is undone by emitting more, which binds them to what follows

### writer

```mach
pub fun writer(b: *Builder, w: Writer) err[Refusal]
```

`w` added to what states records on the object, run by each `finish`

### source

```mach
pub fun source(b: *Builder, name: View) err[Refusal]
```

a source file the object names, stated as a local symbol of the source kind, as an ELF `STT_FILE` symbol. it is no
label, so its name is not one that a label can be found by

### label

```mach
pub fun label(b: *Builder, name: str) res[Label, Refusal]
```

the label named `name`, made local when it is new

### label_bytes

```mach
pub fun label_bytes(b: *Builder, p: *u8, n: usize) res[Label, Refusal]
```

the label named by the `n` bytes at `p`, made local when it is new

### label_of

```mach
pub fun label_of(b: *Builder, id: mink.base.table.Id[mink.base.intern.Name]) res[Label, Refusal]
```

the label named by `id`, a name of the builder's object, made local when it is new, as a caller that interned the
name in the object (`init_named`, `output`) hands the builder its handle. a handle the object holds no name of is
refused

### private_label

```mach
pub fun private_label(b: *Builder, l: Label) bool
```

whether `l` is spelled in the object in the private spelling of the builder's dialect, as elf's `.L`, which no
assembler makes a local symbol of, so it is a symbol only with a binding other objects see

### expose

```mach
pub fun expose(b: *Builder, l: Label, e: Exposure) err[Refusal]
```

make `l` a symbol of the object, or restate how it is one. a local symbol of a label in the private spelling is
refused, since the text that states it makes none: a private label is local by being no symbol

### describe

```mach
pub fun describe(b: *Builder, l: Label, kind: *mink.model.symbol.Kind, size: Size) err[Refusal]
```

label `l`, which is no symbol of its own, stated to name a `kind` of size `size`, as `.type` and `.size` state of a
label in the private spelling. the label stays out of the symbol table, and the symbol the object keeps for it, as
for one a relocation names into a merged section, carries both

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `l` | the label |
| `kind` | what it names, NOTYPE for none stated |
| `size` | its size, none for none stated |
| **returns** | the refusal of a finished builder or of a label it may not restate |

### enter

```mach
pub fun enter(b: *Builder, l: Label) err[Refusal]
```

`l`, not yet placed or given a value, stated an alternate entry: its symbol starts no atom where the format's files are
cut at their symbols and names a further entry into the one it lies in, as mach-o's `.alt_entry`. a label in the
private spelling is no symbol and starts none already, so it states nothing more of it

### entered

```mach
pub fun entered(b: *Builder, l: Label) bool
```

whether `l` is stated an alternate entry (`enter`), false for a label of another builder

### retain

```mach
pub fun retain(b: *Builder, l: Label) err[Refusal]
```

`l` stated a symbol a link keeps though nothing reaches it, and all of its atom with it, as mach-o's `.no_dead_strip`

### retained

```mach
pub fun retained(b: *Builder, l: Label) bool
```

whether `l` is stated a symbol a link keeps unreferenced (`retain`), false for a label of another builder

### mark_symbol

```mach
pub fun mark_symbol(b: *Builder, l: Label, k: *masc.format.dialect.Marking) err[Refusal]
```

`l` marked as the directive of `k` states (`dialect.Marking`), a row of the builder's dialect, as mach-o's
`.weak_def_can_be_hidden`. a label in the private spelling is no symbol, so nothing marks it

### marks

```mach
pub fun marks(b: *Builder, l: Label) u64
```

the bits `l` is marked by (`mark_symbol`), 0 for none and for a label of another builder

### define

```mach
pub fun define(b: *Builder, l: Label) err[Refusal]
```

place `l` at the cursor of the current section

### placed_here

```mach
pub fun placed_here(b: *Builder) opt[Label]
```

the label placed last when it is at the cursor of the current section, nothing written after it, as a function's
label is where `.cfi_startproc` begins its frame. none when no label is there

### copy_started

```mach
pub fun copy_started(b: *Builder, l: Label) opt[View]
```

the copy signature of the copy `l` starts an atom of, where the dialect holds copies as atoms (`section.copy`), none
for a label that starts none

### starts_atom_of_copy

```mach
pub fun starts_atom_of_copy(b: *Builder, l: Label) bool
```

whether `l` starts an atom of a copy, where the dialect holds copies as atoms (`section.copy`)

### bound

```mach
pub fun bound(b: *Builder, l: Label) bool
```

whether `l` is placed or given a value, false for operand.NO_SYMBOL or a handle past the builder's labels

### absolute

```mach
pub fun absolute(b: *Builder, l: Label, value: u64) err[Refusal]
```

`l` made the number `value`, as `.set` makes a symbol of a constant

### common

```mach
pub fun common(b: *Builder, l: Label, size: u64, align: u64) err[Refusal]
```

`l` made common storage of `size` bytes at a boundary of `align`, a power of two, which the linker allocates. the
label must be exposed with a binding other objects see by the time the builder finishes

### equate

```mach
pub fun equate(b: *Builder, l: Label, target: Label, addend: i64) err[Refusal]
```

`l` made to stand for `target` plus `addend`, wherever `target` comes to be

### fall_back

```mach
pub fun fall_back(b: *Builder, l: Label, target: Label, search: *mink.model.symbol.Search) err[Refusal]
```

`l` made a weak external that `target` defines when the link defines it no other way, searched for as `search` states

### line_table

```mach
pub fun line_table(b: *Builder, l: Label) err[Refusal]
```

`l` made the start of the line table the object's format writes its line records to, as a DWARF unit names its table.
the table is laid out when the object is written, so a relocation names it and nothing else does, and the object must
hold line records by then

### names_lines

```mach
pub fun names_lines(b: *Builder, l: Label) bool
```

whether `l` is the line table (`line_table`), false for operand.NO_SYMBOL or a handle past the builder's labels

### bridge

```mach
pub fun bridge(b: *Builder, symbol: Label, thunk: Label, role: *mink.model.bridge.Role) err[Refusal]
```

`thunk` stated as the thunk that bridges `symbol` as `role`, as an arm64ec entry thunk bridges the function it enters.
each label is made a symbol of the object in its own right when the object is handed over, so each must be placed,
given a value or exposed by then

### bridge_count

```mach
pub fun bridge_count(b: *Builder) usize
```

how many bridges the builder was given

### bridge_at

```mach
pub fun bridge_at(b: *Builder, k: usize) Bridged
```

the `k`-th bridge, in the order given

### weaken

```mach
pub fun weaken(b: *Builder, moved: *std.collections.vector.Vector[Moved]) err[Refusal]
```

every exposed weak label with no value of its own, none common, made a weak external with its definition moved by
`weak_default` when the dialect states a search for a bare weak symbol, each as it was kept in `moved`. a label the
source gave an equate or a fallback is left as it is

### unweaken

```mach
pub fun unweaken(b: *Builder, moved: *std.collections.vector.Vector[Moved])
```

the labels `weaken` moved put back as they were

### relocate

```mach
pub fun relocate(b: *Builder, d: Direct) err[Refusal]
```

the relocation `d` stated by itself in the current section

### mark

```mach
pub fun mark(b: *Builder, fixup: masc.core.operand.FixupKind, target: Label) err[Refusal]
```

a relocation of the set's fixup kind `fixup` at the cursor of the current section, naming `target`, as aarch64's
`.tlsdesccall` marks the blr after it: a marker no bits hold, at the cursor, before any alignment between, and kept as
`relocate` keeps one stated by itself, so one past every byte of its section is refused

### direct_count

```mach
pub fun direct_count(b: *Builder) usize
```

how many relocations were stated by themselves (`relocate`)

### direct_at

```mach
pub fun direct_at(b: *Builder, k: usize) Direct
```

the `k`-th relocation stated by itself, its section the one it was stated in

### relocation_name

```mach
pub fun relocation_name(b: *Builder, kind: *mink.model.reloc.Kind) opt[str]
```

the name relocation kind `kind` is stated by for the object's format and the architecture, the one `relocation_named`
reads, none for a kind the format maps no row to

### relocation_named

```mach
pub fun relocation_named(b: *Builder, name: View) opt[*mink.model.reloc.Kind]
```

the relocation kind stated by `name` for the object's format and the architecture (`kind_named`), none when it states
none

### kind_name

```mach
pub fun kind_name(l: *mink.reloc.row.Lookup, kind: *mink.model.reloc.Kind) opt[str]
```

the name `kind` is stated by under the relocation rows `l`: the format's, as elf's `R_RISCV_32`, where it reads back to
the kind, and mink's own where it does not, as for a mach-o section offset, `secrel32`, which no record states, and for
one of the widths mach-o's `ARM64_RELOC_UNSIGNED` names. none for a kind no row writes

### kind_named

```mach
pub fun kind_named(l: *mink.reloc.row.Lookup, name: View) opt[*mink.model.reloc.Kind]
```

the kind `name` states under the relocation rows `l`: the first the format names so, in order of its codes, else the
one mink names so that a row writes, none when neither is

