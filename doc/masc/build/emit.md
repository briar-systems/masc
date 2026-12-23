[masc](../README.md) / [build](README.md) / **emit**

# masc.build.emit

the statements a section takes: instructions in their shortest admitted form, data, fills, alignment and values

an instruction is written in the shortest form the set's compressions and
the selection admit when it is emitted, once, and relaxation then grows
that form, so a compressed branch relaxes through the set's rows like any
other. a branch or jump to a label is written compressed when the set
relaxes the compressed row on that operand, so the layout starts it at its
shortest form and grows it to the shortest that reaches: `beq a0, zero, l`
is c.beqz while l is in reach and beq or the inverted branch past a jal
when it is not. the steps of a longer form that do not take the target are
written in their shortest form, as c.bnez past the jal.

Source: [`src/build/emit.mach`](../../../src/build/emit.mach)

Uses types from [`masc.core.fixup`](../core/fixup.md), [`masc.core.form`](../core/form.md), [`masc.core.inst`](../core/inst.md), [`masc.core.mode`](../core/mode.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.source`](../core/source.md), [`masc.core.state`](../core/state.md).

| Functions | |
| :--- | :--- |
| [`alike`](#alike) | whether `ins` encodes under view `v` in form `form` to the bytes and fixups it encodes to in its own, so text may state it in either: a choice its row's encoding does not read, which the listing may spell to pin its row |
| [`forms`](#forms) | the instructions of `ex` in the forms `expansion` writes them in under view `v` and the modes `modes`, into `out`, or why it refuses them |
| [`record_told`](#record_told) | the facts instructions stated, added to `o` in the order stated, their data owned by `o` |
| [`format`](#format) | the instruction format `f` states with `values`, of its row's operands, at the cursor of the current section under the builder's view, as risc-v's `.insn` states an encoding no catalog row has |
| [`emit`](#emit) | `ins` encoded at the cursor of the current section, with the marker fixup kind `marker` riding beside it, operand.NO_FIXUP for none |
| [`emit_trusted`](#emit_trusted) | `ins` encoded at the cursor of the current section as `emit` encodes it, with its operands and its row taken as the caller selected them: for a caller that chose the row under the view in force and gives values the row admits, so nothing is checked of them and a wrong instruction is the caller's bug |
| [`expansion`](#expansion) | every instruction of `ex`, an expansion of a pseudo instruction, at the cursor of the current section, all or none |
| [`under`](#under) | context `v` the one what is emitted next is written under: the object's, or another the source states, narrower as a source dialect's `.option norvc` or wider as its `.option arch, +zbb` |
| [`object_of`](#object_of) | the object's context, which enters its architecture and states its selection traits |
| [`data`](#data) | the `n` bytes at `p` at the cursor of the current section, which in a section holding no bytes must all be zero and are only its size |
| [`zero`](#zero) | `n` zero bytes at the cursor of the current section, which in a section holding no bytes are only its size |
| [`align`](#align) | the cursor of the current section padded to `al`, refused with a span in a section holding traits, which lays out nothing |
| [`datum`](#datum) | a datum at the cursor of the current section, which folds or relocates as an instruction's fixup does |
| [`datum_own`](#datum_own) | the fixup kind a datum of `basis` and `width` bytes takes unstated, operand.NO_FIXUP when the set relocates none |
| [`datum_kind`](#datum_kind) | the fixup kind that relocates a datum of `basis` and `width` bytes as relocation kind `kind` under the object's format and architecture, none when the set states none |
| [`integer`](#integer) | the low `width` bytes of `value` at the cursor of the current section, in the set's byte order |
| [`difference`](#difference) | the difference `d` as a datum of `width` bytes at the cursor of the current section, a deferred value written FIXED |
| [`deferred`](#deferred) | the difference `d` at the cursor of the current section, written by encoding `how` in `width` bytes, a width of 0 for a leb128 |

---

## Functions

### alike

```mach
pub fun alike(b: *Builder, v: *masc.core.state.Context, ins: *masc.core.inst.Inst, form: masc.core.form.Form) bool
```

whether `ins` encodes under view `v` in form `form` to the bytes and fixups it encodes to in its own, so text may
state it in either: a choice its row's encoding does not read, which the listing may spell to pin its row

### forms

```mach
pub fun forms(b: *Builder, v: *masc.core.state.Context, modes: *masc.core.mode.State, ex: *masc.core.relax.Expansion, out: *masc.core.relax.Expansion) err[Refusal]
```

the instructions of `ex` in the forms `expansion` writes them in under view `v` and the modes `modes`, into `out`, or
why it refuses them. a listing reads a statement back through this, so what it prints is what the builder writes

### record_told

```mach
pub fun record_told(b: *Builder, o: *mink.model.object.Object) err[mink.base.fail.Fail]
```

the facts instructions stated, added to `o` in the order stated, their data owned by `o`

### format

```mach
pub fun format(b: *Builder, f: *masc.core.source.Format, values: *masc.core.operand.Value) err[Refusal]
```

the instruction format `f` states with `values`, of its row's operands, at the cursor of the current section under the
builder's view, as risc-v's `.insn` states an encoding no catalog row has. it is written as given: never compressed,
relaxed or read as a catalog row, its symbols folded and relocated as a catalog row's are

### emit

```mach
pub fun emit(b: *Builder, ins: *masc.core.inst.Inst, marker: masc.core.operand.FixupKind) err[Refusal]
```

`ins` encoded at the cursor of the current section, with the marker fixup kind `marker` riding beside it, operand.NO_FIXUP for none

### emit_trusted

```mach
pub fun emit_trusted(b: *Builder, ins: *masc.core.inst.Inst, marker: masc.core.operand.FixupKind) err[Refusal]
```

`ins` encoded at the cursor of the current section as `emit` encodes it, with its operands and its row taken as the
caller selected them: for a caller that chose the row under the view in force and gives values the row admits, so
nothing is checked of them and a wrong instruction is the caller's bug. it is written in the shortest form the
selection admits, its symbols are recorded and it relaxes as any other. a symbol-holding instruction is still read
against its row as the layout folds it, as a distance the layout measures may be out of its reach

### expansion

```mach
pub fun expansion(b: *Builder, ex: *masc.core.relax.Expansion) err[Refusal]
```

every instruction of `ex`, an expansion of a pseudo instruction, at the cursor of the current section, all or none

### under

```mach
pub fun under(b: *Builder, v: *masc.core.state.Context) err[Refusal]
```

context `v` the one what is emitted next is written under: the object's, or another the source states, narrower as a
source dialect's `.option norvc` or wider as its `.option arch, +zbb`. the context the builder was made under puts the
object's back in force, and any other is the caller's and outlives the builder. it is refused when it views another
register file, is of another catalog or axes, or sets an axis the object does not switch to another value, as
`.option arch, rv32i` in an rv64 object would

### object_of

```mach
pub fun object_of(b: *Builder) *masc.core.state.Context
```

the object's context, which enters its architecture and states its selection traits

### data

```mach
pub fun data(b: *Builder, p: *u8, n: usize) err[Refusal]
```

the `n` bytes at `p` at the cursor of the current section, which in a section holding no bytes must all be zero and
are only its size

### zero

```mach
pub fun zero(b: *Builder, n: u64) err[Refusal]
```

`n` zero bytes at the cursor of the current section, which in a section holding no bytes are only its size

### align

```mach
pub fun align(b: *Builder, al: Align) err[Refusal]
```

the cursor of the current section padded to `al`, refused with a span in a section holding traits, which lays out nothing

### datum

```mach
pub fun datum(b: *Builder, r: Reference) err[Refusal]
```

a datum at the cursor of the current section, which folds or relocates as an instruction's fixup does

### datum_own

```mach
pub fun datum_own(b: *Builder, basis: masc.core.fixup.Basis, width: u8) masc.core.operand.FixupKind
```

the fixup kind a datum of `basis` and `width` bytes takes unstated, operand.NO_FIXUP when the set relocates none

### datum_kind

```mach
pub fun datum_kind(b: *Builder, basis: masc.core.fixup.Basis, width: u8, kind: *mink.model.reloc.Kind) opt[masc.core.operand.FixupKind]
```

the fixup kind that relocates a datum of `basis` and `width` bytes as relocation kind `kind` under the object's format
and architecture, none when the set states none. it is the datum's own kind where that is bound to `kind`, else a kind
a specifier of the set spells on a datum of that own kind under the object's format and binds to `kind`, as x86's
`@DTPOFF` on a 32-bit datum is a thread-local variable's offset in its module's block. it is the check `datum` makes of
a datum's stated kind, so a producer reads the one rule

### integer

```mach
pub fun integer(b: *Builder, value: u64, width: u8) err[Refusal]
```

the low `width` bytes of `value` at the cursor of the current section, in the set's byte order

### difference

```mach
pub fun difference(b: *Builder, d: Difference, width: u8) err[Refusal]
```

the difference `d` as a datum of `width` bytes at the cursor of the current section, a deferred value written
FIXED

### deferred

```mach
pub fun deferred(b: *Builder, d: Difference, how: masc.core.fixup.Encoding, width: u8) err[Refusal]
```

the difference `d` at the cursor of the current section, written by encoding `how` in `width` bytes, a width of 0 for a
leb128. its labels need not be placed yet: once laid out it folds when both labels lie in one section with nothing
between that the linker may resize, a fixed width is relocated by the set's relative datum when the label subtracted
is the datum's own place, and either is relocated by the set's pair for its encoding and width when the linker may
resize code between them. labels of two sections relocate in a fixed width whose label subtracted lies in the
datum's section, or in any fixed width the set has a difference row for, whatever sections they lie in or whether they
are placed at all (`encode_difference`), and every other difference of labels of two sections, or of a subtracted
label never placed, is refused at finish

