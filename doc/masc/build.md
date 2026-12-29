[masc](README.md) / **build**

# masc.build

the instruction-level builder: encodes into sections of a mink object, with labels, relaxation, relocations and its statement record

a builder holds the sections of one object over one registered set and a
selection. each section is a list of fragments, an instruction, data bytes,
a zero fill or an alignment, and its cursor is its end, so switching keeps
every section's place. labels are the handles a symbolic operand names, and
a label is local until it is exposed with a binding, a visibility and a kind.

the builder is one module per part, each below the ones that read it:
refusal, state, trait, section, label, frame, layout, emit, encode and
object. this module makes, finishes and reads a builder, and a consumer
imports each part for what that part declares.

every fragment is written under a context, the object's or another the
caller states over the same register file, narrower as a source dialect's
`.option norvc` keeps instructions full length or wider as `.option arch,
+zbb` admits what the object's selection lacks. its admission, its encoding,
its shortest form, its relaxation and its code fill are that context's. what
the object states as a whole is the object's: its architecture is entered by
the object's context, its selection traits are the object's selection's, and
a derived trait holds when the object's context or any context written under
admits it. a convention trait is the caller's abi row's, a fixed one the
architecture row's, and a source trait the source's or the set's default.

the surface a consumer builds against is frozen: `init`, `traits`, `make`,
`switch`, `label`, `define`, `expose`, `align`, `data`, `datum`, `finish`,
`take`, `Size`, the typed `Refusal`, `cfi` with its frame calls and
`ct_begin` and `ct_end`. it grows by new calls, never by changing these. masc
owns every byte count after relaxation, so a consumer reads `Size`, the
layout and the listing and never restates one.

the builder makes its object with itself and builds into it, so every name
it interns is a name of the object from the start and a finish copies none.
a caller that interned names first hands them over with `init_named` and
names a label by its handle with `label_of`. `finish` lends the object, which
the builder keeps reading names from for the listing, and `take` hands it
over once nothing more is read.

nothing here names an architecture or a format: the fill, the relaxations,
the compressions, the bindings and the markers are the set's, and sections,
symbols and relocations are mink's neutral rows.

Source: [`src/build.mach`](../../src/build.mach)

Uses types from [`masc.build.stats`](build/stats.md), [`masc.core.mode`](core/mode.md), [`masc.core.operand`](core/operand.md), [`masc.core.set`](core/set.md), [`masc.core.state`](core/state.md).

| Functions | |
| :--- | :--- |
| [`enters`](#enters) | whether the object's context `object`, of the set `s`, enters the set's architecture `arch`, as every object the set writes for `arch` must, refused naming what it lacks |
| [`init`](#init) | a builder of an object for `arch` in format `format` over `s`, under the object's context `object`, which the caller makes with `set.make` and keeps, with its selection and view, until the builder is released |
| [`init_named`](#init_named) | a builder as `init` makes one, whose object's names start as `names`, so every handle the caller interned in them names the same bytes in the object and names a label by `label_of` |
| [`object_name`](#object_name) | the object's name, empty until `name_object` names it |
| [`name_object`](#name_object) | the object named `name`, which its maker states is no other object's in a link, as the path a link reads it from or the module it is built from |
| [`output`](#output) | the builder's object, whose names are the builder's, lent until `take` or `dnit` |
| [`mapping_of`](#mapping_of) | the mapping symbols an object of `arch` in `format` may hold, as mink's pair of them states them, whether or not the pair expects them |
| [`set_of`](#set_of) | the set the builder encodes over |
| [`arch_of`](#arch_of) | the architecture of the builder's object |
| [`format_of`](#format_of) | the format of the builder's object |
| [`formats_of`](#formats_of) | the formats the builder reads its object's format through |
| [`naming`](#naming) | how the object's format names sections |
| [`modes_of`](#modes_of) | the assembler modes the next statement is read under, which the reader of each statement reads them through |
| [`set_mode`](#set_mode) | the mode of `to` at its value for the statements after, as the caller's flags start the source and a directive changes it between statements |
| [`dnit`](#dnit) | give back everything the builder owns, its object with it unless `take` handed it over |
| [`layout`](#layout) | every section laid out to a fixed point from what was emitted, so the places of labels and the sizes of sections are final until something more is emitted |
| [`measure`](#measure) | records the layout and encode times of this builder's work in `s`, which the caller keeps, zeroed, until the builder is released |
| [`size_of`](#size_of) | the length of section `s` in the last layout |
| [`finish`](#finish) | the builder laid out to a fixed point and encoded into its object, lent to the caller until `take` or `dnit` |
| [`release`](#release) | the object stated built for the system and versions of `r`, over any stated before, as clang takes the last |
| [`released`](#released) | the system and versions the object is stated built for, none where a source states none |
| [`signify`](#signify) | the object states which of its symbols' addresses are significant (mink.format.significance), none until `addressed` names one, so a link folding identical code keeps apart what code compares the addresses of |
| [`addressed`](#addressed) | the address of label `l` stated significant, the object stating significance |
| [`signifies`](#signifies) | whether the source stated which addresses are significant |
| [`addressed_label`](#addressed_label) | whether the source stated the address of label `l` significant |
| [`take`](#take) | the finished object handed over, which the caller releases |
| [`realigned_all`](#realigned_all) | the alignments the linker realigns in the last layout, in section order and then offset order, where their padding is not what the alignment asked for |
| [`place_of`](#place_of) | where `l` lies once the layout is settled, in the finished object or after `layout`, none for a label never defined |
| [`symbol_of`](#symbol_of) | the symbol of the finished object `l` became, none for a local label no relocation names |
| [`label_name`](#label_name) | the name `l` was made with, none for an anonymous label or one of another builder |
| [`section_count`](#section_count) | how many sections the builder has opened |
| [`told_count`](#told_count) | how many facts the instructions the set reads as what they state stated, which `told_at` bounds |
| [`told_at`](#told_at) | fact `i` of those the instructions the set reads as what they state stated, in the order stated |
| [`row_said`](#row_said) | the setting an instruction the set reads as what it states stated of axis `x`, none when none did |
| [`setting_of`](#setting_of) | the setting the value `n` of an instruction's operand states of axis `x` in the builder's format, as `stated_by` maps it, none when the format maps it to none |
| [`opened`](#opened) | what section `s` was opened as, which `section_count` bounds |
| [`statement_count`](#statement_count) | how many statements section `s` holds, 0 for a section of another builder |
| [`statement`](#statement) | statement `j` of section `s`, which `statement_count` bounds |
| [`plain_encoding`](#plain_encoding) | the bytes statement `j` of section `s` encodes to, made once when it was emitted, none for a statement that is no plain instruction (`masc.build.state.Code.plain`) or that carries a marker, whose bytes the layout or a relocation decides |
| [`maps`](#maps) | whether an object of the builder holds mapping symbols, which mark where its code and data start |
| [`spot_of`](#spot_of) | where `l` is placed in the statement record, none for a label not placed or of another builder |
| [`home`](#home) | the label whose place `l` names: the label its own definition moved to when a finish moved a bare weak definition, else `l` itself |
| [`exposure_of`](#exposure_of) | what makes `l` a symbol of the object, none for a local label or one of another builder |
| [`description_of`](#description_of) | what `l` states of itself while it is no symbol of its own (`build.label.describe`), none where nothing is stated |
| [`value_of`](#value_of) | what `l` is given in place of a place, none for a label placed, never given a value, or of another builder |
| [`stem_of`](#stem_of) | the stem and number the object spells `l` by, once finished: the stem it was made with, or the stem `stem_for` gives a label made anonymous |
| [`source_count`](#source_count) | how many source files the object names |
| [`source_at`](#source_at) | the name of source file `i`, in the order stated, which `source_count` bounds |
| [`writer_context`](#writer_context) | the context of the first writer whose records `record` states, nil for none, as a module that added a writer finds its own facts on a builder again |
| [`records`](#records) | whether a writer states records on the object, facts that are no statement of a section, but the writer whose context is `besides`, nil for none, whose records the caller states itself |
| [`handed_over`](#handed_over) | whether the object is finished and still the builder's, so the statement record and the layout are final and its names are read |

---

## Functions

### enters

```mach
pub fun enters(s: *masc.core.set.Set, arch: *mink.catalog.arch.Arch, object: *masc.core.state.Context) err[Refusal]
```

whether the object's context `object`, of the set `s`, enters the set's architecture `arch`, as every object the set
writes for `arch` must, refused naming what it lacks

### init

```mach
pub fun init(a: *std.allocator.Allocator, formats: *mink.format.registry.Registry, s: *masc.core.set.Set, object: *masc.core.state.Context, arch: *mink.catalog.arch.Arch, format: *mink.catalog.format.Format) res[Builder, Refusal]
```

a builder of an object for `arch` in format `format` over `s`, under the object's context `object`, which the caller
makes with `set.make` and keeps, with its selection and view, until the builder is released. the builder keeps its own
copy of the context and writes only that, so one context serves builders side by side. a format that encodes no traits
for the architecture is refused naming it. the object's conventions are the abi row `traits` names

### init_named

```mach
pub fun init_named(a: *std.allocator.Allocator, formats: *mink.format.registry.Registry, s: *masc.core.set.Set, object: *masc.core.state.Context, arch: *mink.catalog.arch.Arch, format: *mink.catalog.format.Format, names: mink.base.intern.Interner) res[Builder, Refusal]
```

a builder as `init` makes one, whose object's names start as `names`, so every handle the caller interned in them names
the same bytes in the object and names a label by `label_of`. the builder owns `names` from then on, refused or not,
and `names` lives in `a`

### object_name

```mach
pub fun object_name(b: *Builder) View
```

the object's name, empty until `name_object` names it

### name_object

```mach
pub fun name_object(b: *Builder, name: View) err[Refusal]
```

the object named `name`, which its maker states is no other object's in a link, as the path a link reads it from or
the module it is built from. a format with no weak definition, as coff's, moves one to a default symbol other objects
see, and the object's name is what keeps that symbol apart from every other object's (`label.weaken`)

### output

```mach
pub fun output(b: *Builder) *mink.model.object.Object
```

the builder's object, whose names are the builder's, lent until `take` or `dnit`. a name the caller interns in it
names a label by `label_of`, and once finished the caller may add to it what the builder does not state

### mapping_of

```mach
pub fun mapping_of(formats: *mink.format.registry.Registry, arch: *mink.catalog.arch.Arch, format: *mink.catalog.format.Format) opt[*mink.format.pair.Mapping]
```

the mapping symbols an object of `arch` in `format` may hold, as mink's pair of them states them, whether or not the
pair expects them. a format that states nothing for the architecture marks nothing

### set_of

```mach
pub fun set_of(b: *Builder) *masc.core.set.Set
```

the set the builder encodes over

### arch_of

```mach
pub fun arch_of(b: *Builder) *mink.catalog.arch.Arch
```

the architecture of the builder's object

### format_of

```mach
pub fun format_of(b: *Builder) *mink.catalog.format.Format
```

the format of the builder's object

### formats_of

```mach
pub fun formats_of(b: *Builder) *mink.format.registry.Registry
```

the formats the builder reads its object's format through

### naming

```mach
pub fun naming(b: *Builder) *mink.format.contract.Naming
```

how the object's format names sections

### modes_of

```mach
pub fun modes_of(b: *Builder) *masc.core.mode.State
```

the assembler modes the next statement is read under, which the reader of each statement reads them through

### set_mode

```mach
pub fun set_mode(b: *Builder, to: masc.core.mode.Setting) err[Refusal]
```

the mode of `to` at its value for the statements after, as the caller's flags start the source and a directive changes
it between statements

### dnit

```mach
pub fun dnit(b: *Builder)
```

give back everything the builder owns, its object with it unless `take` handed it over

### layout

```mach
pub fun layout(b: *Builder) err[Refusal]
```

every section laid out to a fixed point from what was emitted, so the places of labels and the sizes of sections are
final until something more is emitted. it starts from the instructions as emitted, so a refused layout leaves no growth
behind

### measure

```mach
pub fun measure(b: *Builder, s: *masc.build.stats.Stats)
```

records the layout and encode times of this builder's work in `s`, which the caller keeps, zeroed, until the builder
is released. nil stops it, and a builder never given one reads no clock

### size_of

```mach
pub fun size_of(b: *Builder, s: Section) u64
```

the length of section `s` in the last layout

### finish

```mach
pub fun finish(b: *Builder) res[*mink.model.object.Object, Refusal]
```

the builder laid out to a fixed point and encoded into its object, lent to the caller until `take` or `dnit`.
once the object is built every writer states its records on it, in the order added. a finish is all or none: a
refused one gives back every record of the object and every name the finish interned, and leaves the builder as it
was, to be emitted into and finished again, when the layout is made anew and every writer states its records again.
a constant-time range, a data region or a frame left open is refused before anything changes

### release

```mach
pub fun release(b: *Builder, r: Release) err[Refusal]
```

the object stated built for the system and versions of `r`, over any stated before, as clang takes the last. refused in
a format that states none (`dialect.Dialect.versioned`), and for a version no directive states (`dialect.states_version`)

### released

```mach
pub fun released(b: *Builder) opt[Release]
```

the system and versions the object is stated built for, none where a source states none

### signify

```mach
pub fun signify(b: *Builder)
```

the object states which of its symbols' addresses are significant (mink.format.significance), none until `addressed`
names one, so a link folding identical code keeps apart what code compares the addresses of

### addressed

```mach
pub fun addressed(b: *Builder, l: Label) err[Refusal]
```

the address of label `l` stated significant, the object stating significance. the symbol the label becomes carries
it whenever it is made, and for a weak label `weaken` moves, so does the default that holds its definition

### signifies

```mach
pub fun signifies(b: *Builder) bool
```

whether the source stated which addresses are significant

### addressed_label

```mach
pub fun addressed_label(b: *Builder, l: Label) bool
```

whether the source stated the address of label `l` significant

### take

```mach
pub fun take(b: *Builder) res[mink.model.object.Object, Refusal]
```

the finished object handed over, which the caller releases. the builder holds an empty object from then on and reads
no name, so the listing and every name the builder answers are read before. refused before a finish, or once taken

### realigned_all

```mach
pub fun realigned_all(b: *Builder) Realignments
```

the alignments the linker realigns in the last layout, in section order and then offset order, where their padding is
not what the alignment asked for. the rows are the builder's and are valid until it is next laid out or released

### place_of

```mach
pub fun place_of(b: *Builder, l: Label) opt[mink.model.object.Place]
```

where `l` lies once the layout is settled, in the finished object or after `layout`, none for a label never defined

### symbol_of

```mach
pub fun symbol_of(b: *Builder, l: Label) opt[mink.base.table.Id[mink.model.object.Symbol]]
```

the symbol of the finished object `l` became, none for a local label no relocation names

### label_name

```mach
pub fun label_name(b: *Builder, l: Label) opt[View]
```

the name `l` was made with, none for an anonymous label or one of another builder

### section_count

```mach
pub fun section_count(b: *Builder) usize
```

how many sections the builder has opened

### told_count

```mach
pub fun told_count(b: *Builder) usize
```

how many facts the instructions the set reads as what they state stated, which `told_at` bounds

### told_at

```mach
pub fun told_at(b: *Builder, i: usize) StatedFact
```

fact `i` of those the instructions the set reads as what they state stated, in the order stated

### row_said

```mach
pub fun row_said(b: *Builder, x: *mink.catalog.trait.Axis) opt[mink.catalog.trait.Setting]
```

the setting an instruction the set reads as what it states stated of axis `x`, none when none did

### setting_of

```mach
pub fun setting_of(b: *Builder, x: *mink.catalog.trait.Axis, n: u64) opt[mink.catalog.trait.Setting]
```

the setting the value `n` of an instruction's operand states of axis `x` in the builder's format, as `stated_by`
maps it, none when the format maps it to none

### opened

```mach
pub fun opened(b: *Builder, s: Section) Opened
```

what section `s` was opened as, which `section_count` bounds

### statement_count

```mach
pub fun statement_count(b: *Builder, s: Section) usize
```

how many statements section `s` holds, 0 for a section of another builder

### statement

```mach
pub fun statement(b: *Builder, s: Section, j: usize, values: *masc.core.operand.Value) Statement
```

statement `j` of section `s`, which `statement_count` bounds. an instruction's values are copied into `values`, which
holds row.MAX_OPERANDS, and its lists and literals point into the builder, valid until it is next written or released

### plain_encoding

```mach
pub fun plain_encoding(b: *Builder, s: Section, j: usize) opt[View]
```

the bytes statement `j` of section `s` encodes to, made once when it was emitted, none for a statement that is no
plain instruction (`masc.build.state.Code.plain`) or that carries a marker, whose bytes the layout or a relocation
decides

### maps

```mach
pub fun maps(b: *Builder) bool
```

whether an object of the builder holds mapping symbols, which mark where its code and data start

### spot_of

```mach
pub fun spot_of(b: *Builder, l: Label) opt[Spot]
```

where `l` is placed in the statement record, none for a label not placed or of another builder

### home

```mach
pub fun home(b: *Builder, l: Label) Label
```

the label whose place `l` names: the label its own definition moved to when a finish moved a bare weak definition,
else `l` itself

### exposure_of

```mach
pub fun exposure_of(b: *Builder, l: Label) opt[Exposure]
```

what makes `l` a symbol of the object, none for a local label or one of another builder

### description_of

```mach
pub fun description_of(b: *Builder, l: Label) opt[Description]
```

what `l` states of itself while it is no symbol of its own (`build.label.describe`), none where nothing is stated

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `l` | the label |
| **returns** | what it states, none for nothing or a label of another builder |

### value_of

```mach
pub fun value_of(b: *Builder, l: Label) opt[Value]
```

what `l` is given in place of a place, none for a label placed, never given a value, or of another builder

### stem_of

```mach
pub fun stem_of(b: *Builder, l: Label) opt[Stem]
```

the stem and number the object spells `l` by, once finished: the stem it was made with, or the stem `stem_for` gives
a label made anonymous. none for a named label or one of another builder

### source_count

```mach
pub fun source_count(b: *Builder) usize
```

how many source files the object names

### source_at

```mach
pub fun source_at(b: *Builder, i: usize) View
```

the name of source file `i`, in the order stated, which `source_count` bounds

### writer_context

```mach
pub fun writer_context(b: *Builder, record: fun(ptr, *Builder, *mink.model.object.Object) err[Refusal]) ptr
```

the context of the first writer whose records `record` states, nil for none, as a module that added a writer finds
its own facts on a builder again

### records

```mach
pub fun records(b: *Builder, besides: ptr) bool
```

whether a writer states records on the object, facts that are no statement of a section, but the writer whose context
is `besides`, nil for none, whose records the caller states itself

### handed_over

```mach
pub fun handed_over(b: *Builder) bool
```

whether the object is finished and still the builder's, so the statement record and the layout are final and its
names are read

