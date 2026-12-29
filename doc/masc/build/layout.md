[masc](../README.md) / [build](README.md) / **layout**

# masc.build.layout

the layout: placing every fragment, folding fixups and growing forms by relaxation until the sections settle

`finish` lays the sections out to a fixed point, encodes every fragment and
hands back mink's neutral object. a fixup of any step of an instruction's
form, grown or not, folds into its bytes when its operand is relative or a
pc-relative address, its target is a label of the same section that cannot
be preempted, in the same atom where the format's files are cut at their
symbols, its relocation kind is plain pc-relative, and no instruction the
linker may resize lies between. every other fixup becomes a relocation
through the set's bindings, and one that would fold but for such an
instruction holds in its field the distance as laid out, so code read before
the link, as the constant-time walk reads it, follows it to where the label
is (`laid`). an instruction grows by the set's relaxation
rows when its target is out of range, measured by the layout whether or not
the fixup folds, or when only the linker knows the target, as a branch to
an undefined symbol is grown. growth is the only change a pass makes to
an instruction, and every length is the length of an encoding, never a sum
of field widths.

the layout ends within a stated bound of passes. it starts every
instruction at its shortest form and only ever grows one, so a pass that
does not end grows at least one instruction by one relaxation, and an
instruction grows at most as many times as its row's chain of relaxations
is long (`relax.depth`), which the set's check bounds. with n instructions
of chains d1..dn, the layout takes at most 1 + d1 + ... + dn passes, and a
layout that has not settled by then, which only a set whose lengths depend
on their values could make, is refused rather than run on.

Source: [`src/build/layout.mach`](../../../src/build/layout.mach)

Uses types from [`masc.core.field`](../core/field.md), [`masc.core.fixup`](../core/fixup.md), [`masc.core.inst`](../core/inst.md), [`masc.core.mode`](../core/mode.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.row`](../core/row.md), [`masc.core.state`](../core/state.md).

| Functions | |
| :--- | :--- |
| [`recall`](#recall) | the stored values of `c` copied into `out`, the values they hold within them and their literals pointed at the stores, which do not move while they are read |
| [`spanned`](#spanned) | `ins` encoded under view `v` in scratch and left as found, its length with the first of its fixups that covers more than the `left` instructions from it to its sequence's end, and the marker its span states under the modes `modes` |
| [`spans`](#spans) | the split and marker of `got` from the spans of the fixups from `marks` of one encoded instruction: the first fixup that covers more than the `left` instructions from it to its sequence's end, and the marker its span states under the modes `modes` |
| [`aligned`](#aligned) | the alignment `area` is finished with: what was asked, raised to the shortest fill pattern the object's selection admits when it holds an instruction, which is the set's own statement of its smallest instruction |
| [`realigned`](#realigned) | whether alignment fragment `j` of `area` is realigned by the linker: code alignment after an instruction it may resize |
| [`place`](#place) | every fragment of `area` placed from the sizes of the last pass, and its marker counts taken |
| [`laid`](#laid) | the distance from fragment `j` of section `s` to the symbol operand `k` of row `r` holding `v` names as a distance from the program counter, as the layout lays it out, where it would fold but for an instruction the linker may resize lying between, none where it folds or is the linker's for any other reason |
| [`distance`](#distance) | the distance from fragment `j` of section `s` to label `id` plus `addend` under fixup kind `fixup`, none when the assembler cannot know it: the label is elsewhere or undefined, other objects may preempt it, the kind is not plainly pc-relative, or an instruction the linker may resize lies between |
| [`folds_kind`](#folds_kind) | whether the builder folds a fixup of relocation kind `kind`, nil for none, when its target is a label it measures: a plainly pc-relative kind, no got, page, thread-local or partner kind, as a branch to a local label |
| [`folds`](#folds) | whether the builder folds a fixup of relocation kind `kind` held by value `v` of operand `desc`, nil for a datum, to a label of the fragment's own section that other objects cannot preempt, when no instruction the linker may resize lies between them: an operand naming its target by its distance from the program counter, or a datum, of a kind `folds_kind` folds |
| [`form`](#form) | the instructions fragment `j` of section `s` is at depth `c.depth`, into `out`, answering whether the step taking the target is out of range and its row has a longer form |
| [`pad`](#pad) | `size` bytes of padding for `al` appended to `area`: its fill byte, the set's code fill view `v` admits in code, or zeros |
| [`spread`](#spread) | difference `g` measured in the current pass, refused naming its label at a cycle of equates |
| [`leb_size`](#leb_size) | the bytes a leb128 of `value` takes at its shortest, signed when `how` is SLEB |
| [`lengthen`](#lengthen) | leb128 fragment `f` of difference `g` grown to the length of the value the current pass measures, whether the linker may resize code between its labels or not |
| [`atom_of`](#atom_of) | the symbol a relocation names placed label `m` by where the format's files are cut at their symbols (`contract.Cut.symbols`): the latest placed exposed label at or before it in its section that is no alternate entry, none where the format cuts no section, for a relocation a debugging section holds (`debug`), which names the label's section, or with no such label |
| [`within_atom`](#within_atom) | whether no atom starts at the place of label `m`: the exposed label at or before it lies before it, or, in the places before every one, it lies past the section's start |
| [`index_atoms`](#index_atoms) | the index of atoms made of the labels as placed but the alternate entries, which start none and lie in the atom before them, where the format's files are cut at their symbols, false when it could not grow |
| [`apart`](#apart) | whether labels `p` and `q`, placed in one section, lie in two atoms where the format's files are cut at their symbols, so their difference is the linker's |

---

## Functions

### recall

```mach
pub fun recall(b: *Builder, c: *Code, out: *masc.core.operand.Value)
```

the stored values of `c` copied into `out`, the values they hold within them and their literals pointed at the stores,
which do not move while they are read

### spanned

```mach
pub fun spanned(b: *Builder, v: *masc.core.state.Context, modes: *masc.core.mode.State, ins: *masc.core.inst.Inst, left: u32) res[Measured, masc.core.field.Refusal]
```

`ins` encoded under view `v` in scratch and left as found, its length with the first of its fixups that covers more than the
`left` instructions from it to its sequence's end, and the marker its span states under the modes `modes`

### spans

```mach
pub fun spans(b: *Builder, modes: *masc.core.mode.State, marks: usize, left: u32, got: *Measured)
```

the split and marker of `got` from the spans of the fixups from `marks` of one encoded instruction: the first fixup
that covers more than the `left` instructions from it to its sequence's end, and the marker its span states under the
modes `modes`

### aligned

```mach
pub fun aligned(b: *Builder, area: *Area) u64
```

the alignment `area` is finished with: what was asked, raised to the shortest fill pattern the object's selection
admits when it holds an instruction, which is the set's own statement of its smallest instruction

### realigned

```mach
pub fun realigned(area: *Area, j: usize, al: *Align) bool
```

whether alignment fragment `j` of `area` is realigned by the linker: code alignment after an instruction it may resize

### place

```mach
pub fun place(b: *Builder, area: *Area, s: u32) err[Refusal]
```

every fragment of `area` placed from the sizes of the last pass, and its marker counts taken. code
alignment after a marked instruction pads its worst case, the boundary less the shortest instruction its
view admits, and is itself marked, since the linker shrinks it and listed in the builder's realigned alignments

### laid

```mach
pub fun laid(b: *Builder, s: u32, j: u32, r: *masc.core.row.Row, k: u32, v: *masc.core.operand.Value) opt[i64]
```

the distance from fragment `j` of section `s` to the symbol operand `k` of row `r` holding `v` names as a distance from
the program counter, as the layout lays it out, where it would fold but for an instruction the linker may resize lying
between, none where it folds or is the linker's for any other reason. the field of such an operand, whose relocation
the linker applies after resizing, holds it, so code read before the link, as the constant-time walk reads it, goes
where it will after

### distance

```mach
pub fun distance(b: *Builder, s: u32, j: u32, id: u32, addend: i64, fixup: masc.core.operand.FixupKind) opt[i64]
```

the distance from fragment `j` of section `s` to label `id` plus `addend` under fixup kind `fixup`, none when the
assembler cannot know it: the label is elsewhere or undefined, other objects may preempt it, the kind is not plainly
pc-relative, or an instruction the linker may resize lies between

### folds_kind

```mach
pub fun folds_kind(kind: *mink.model.reloc.Kind) bool
```

whether the builder folds a fixup of relocation kind `kind`, nil for none, when its target is a label it measures: a
plainly pc-relative kind, no got, page, thread-local or partner kind, as a branch to a local label

### folds

```mach
pub fun folds(desc: *masc.core.operand.Operand, v: *masc.core.operand.Value, kind: *mink.model.reloc.Kind) bool
```

whether the builder folds a fixup of relocation kind `kind` held by value `v` of operand `desc`, nil for a datum, to a
label of the fragment's own section that other objects cannot preempt, when no instruction the linker may resize lies
between them: an operand naming its target by its distance from the program counter, or a datum, of a kind
`folds_kind` folds. a reader of an object asks it of a relocation the object holds against such a label, which a
reassembly would not keep

### form

```mach
pub fun form(b: *Builder, s: u32, j: u32, c: *Code, out: *masc.core.relax.Expansion) res[bool, Refusal]
```

the instructions fragment `j` of section `s` is at depth `c.depth`, into `out`, answering whether the step taking the
target is out of range and its row has a longer form

### pad

```mach
pub fun pad(b: *Builder, area: *Area, al: *Align, v: *masc.core.state.Context, size: u64) err[Refusal]
```

`size` bytes of padding for `al` appended to `area`: its fill byte, the set's code fill view `v` admits in code, or zeros

### spread

```mach
pub fun spread(b: *Builder, g: *Gap) res[Spread, Refusal]
```

difference `g` measured in the current pass, refused naming its label at a cycle of equates

### leb_size

```mach
pub fun leb_size(how: masc.core.fixup.Encoding, value: i64) u64
```

the bytes a leb128 of `value` takes at its shortest, signed when `how` is SLEB

### lengthen

```mach
pub fun lengthen(b: *Builder, f: *Fragment, g: *Gap) bool
```

leb128 fragment `f` of difference `g` grown to the length of the value the current pass measures, whether the
linker may resize code between its labels or not. it never shrinks,
so the layout settles, and a difference the layout cannot measure keeps its length until finish refuses it

### atom_of

```mach
pub fun atom_of(b: *Builder, m: *Mark, debug: bool) opt[Based]
```

the symbol a relocation names placed label `m` by where the format's files are cut at their symbols
(`contract.Cut.symbols`): the latest placed exposed label at or before it in its section that is no alternate entry,
none where the format cuts no section, for a relocation a debugging section holds (`debug`), which names the label's section, or with no such
label

### within_atom

```mach
pub fun within_atom(b: *Builder, m: *Mark) bool
```

whether no atom starts at the place of label `m`: the exposed label at or before it lies before it, or, in the places
before every one, it lies past the section's start

### index_atoms

```mach
pub fun index_atoms(b: *Builder) bool
```

the index of atoms made of the labels as placed but the alternate entries, which start none and lie in the atom before
them, where the format's files are cut at their symbols, false when it
could not grow

### apart

```mach
pub fun apart(b: *Builder, p: *Mark, q: *Mark) bool
```

whether labels `p` and `q`, placed in one section, lie in two atoms where the format's files are cut at their symbols,
so their difference is the linker's

