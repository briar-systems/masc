[masc](../README.md) / [core](README.md) / **relax**

# masc.core.relax

the relaxation rows of an instruction set

a relaxation names a row and its relative operand, and the longer forms the
builder rewrites the row as when the operand's target is out of range or
only the linker knows it: one or more rows, each operand's value taken from
the row it replaces, a fixed register or immediate, or the target. a row
whose longer form differs by context has a form for each, and the first
whose every row the context admits is taken: x86 jmp rel8, one row at every
code width, becomes jmp rel16 in 16-bit code and jmp rel32 in 32- and
64-bit code, and a risc-v beq becomes bne past a jal to the target. a form's
steps that do not take the target are written in the shortest form the
caller's `Shorten` gives, as risc-v's inverted branch is c.bnez when the
selection holds C. the builder only ever replaces a row by
its longer form, and the set's check refuses a chain of relaxations that
does not end, so its fixed point terminates.

Source: [`src/core/relax.mach`](../../../src/core/relax.mach)

Uses types from [`masc.core.dispatch`](dispatch.md), [`masc.core.field`](field.md), [`masc.core.form`](form.md), [`masc.core.index`](index.md), [`masc.core.inst`](inst.md), [`masc.core.invert`](invert.md), [`masc.core.operand`](operand.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Source`](#source) | `tag` | where one operand of the longer form takes its value from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count |
| [`Step`](#step) | `rec` | one instruction of a longer form |
| [`Steps`](#steps) | `rec` | steps as a pointer to static steps and a count |
| [`Forms`](#forms) | `rec` | longer forms as a pointer to static forms, each its steps, and a count |
| [`Relaxation`](#relaxation) | `rec` | a row's longer forms, for when its relative operand's target is out of range |
| [`Relaxations`](#relaxations) | `rec` | relaxations as a pointer to static relaxations and a count, with the index that finds one by the key of its row |
| [`Emitted`](#emitted) | `rec` | one instruction of an expansion |
| [`Expansion`](#expansion) | `rec` | the instructions a relaxation or a pseudo instruction becomes |
| [`Shorten`](#shorten) | `rec` | how a step of a longer form that does not take the target is written shorter, as the builder writes an instruction in the shortest form its view admits |
| [`Origin`](#origin) | `rec` | the shorter instruction one instruction is the longer form of |

| Functions | |
| :--- | :--- |
| [`start`](#start) | step `e` started as row `r` with marker `marker` in form `f`, every field but its values, which the caller writes |
| [`find`](#find) | the relaxation of row `r`, found by the row's key through the relaxations' index |
| [`form_of`](#form_of) | the form of `rx` the context takes: its first whose every row the context admits, none when it admits none |
| [`far`](#far) | whether a target `distance` bytes from the start of an instruction of `rx`'s row is past the range of its relative operand |
| [`expand`](#expand) | the instructions `from` becomes under the form of `rx` the context takes, for a target `distance` bytes from its start, each in the encoding form of `from` |
| [`target_step`](#target_step) | the step of `form` that takes the target |
| [`grown`](#grown) | the form `ins` takes after `levels` of the set's relaxations, each a relaxation of the single step the level before became, into `out`, with the index of the step that takes the target in `target` |
| [`reaches`](#reaches) | whether step `target` of the form `out` reaches a target `reach` bytes from the form's start, none for a target only the linker knows: it does when its row has no relaxation, or its relaxed operand holds no symbol, or the target is known and in range |
| [`length`](#length) | how many bytes the steps of `out` take together, none when one does not encode |
| [`origin`](#origin-1) | the shorter instruction that `ins` is the whole longer form of under the context, none for one no relaxation makes, one whose operands the shorter row does not take, or one that is a step of several |
| [`depth`](#depth) | how many relaxations row `r` can grow by in any context, following the step of each form that takes the target, the deepest of them, which the set's check bounds by refusing a chain that does not end |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SOURCES` | `Sources` | `Sources{...}` | no source |
| `NO_STEPS` | `Steps` | `Steps{...}` | no step |
| `NO_FORMS` | `Forms` | `Forms{...}` | no longer form |
| `NO_RELAXATIONS` | `Relaxations` | `Relaxations{...}` | the relaxations of a set with none |
| `MAX_STEPS` | `u32` | `8` | the most instructions an expansion holds |
| `AS_IS` | `Shorten` | `Shorten{...}` | every step written as its form states it |
| `CHAIN` | `str` | `"relaxation grows a step of a longer form"` | why `grown` refused: a level past one that became several steps, or a form `expand` refused |
| `REFUSE` | `str` | `"longer form refused"` |  |

## Types

### Source

```mach
pub tag Source: u8 {
    operand: u8;
    flipped: masc.core.invert.Flip;
    shifted: masc.core.invert.Shift;
    target;
    past;
    register:  u32;
    immediate: i64;
    none;
}
```

where one operand of the longer form takes its value from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the value of this operand of the row relaxed |
| `flipped` | `masc.core.invert.Flip` | an operand of the row relaxed with bits flipped, as its inverse states it |
| `shifted` | `masc.core.invert.Shift` | an immediate operand of the row relaxed plus a constant, as its inverse states it |
| `target` |  | the target of the relaxed operand, measured from this instruction |
| `past` |  | a target just past the end of the longer form, as an inverted branch skips the far jump |
| `register` | `u32` | the register at this row of the file, as x0 of a risc-v jal |
| `immediate` | `i64` | this immediate |
| `none` |  | no value, for an absent optional operand |

### Sources

```mach
pub rec Sources {
    at:  *Source;
    len: u32;
}
```

sources as a pointer to static sources and a count

### Step

```mach
pub rec Step {
    row:    u32;
    values: Sources;
}
```

one instruction of a longer form

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row it encodes, by its index in the set's rows |
| `values` | `Sources` | where each of its operands takes its value from, one per operand of the row |

### Steps

```mach
pub rec Steps {
    at:  *Step;
    len: u32;
}
```

steps as a pointer to static steps and a count

### Forms

```mach
pub rec Forms {
    at:  *Steps;
    len: u32;
}
```

longer forms as a pointer to static forms, each its steps, and a count

### Relaxation

```mach
pub rec Relaxation {
    row:     u32;
    operand: u8;
    forms:   Forms;
}
```

a row's longer forms, for when its relative operand's target is out of range

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row relaxed, by its index in the set's rows |
| `operand` | `u8` | its relative operand whose range decides |
| `forms` | `Forms` | the instructions it becomes, exactly one of each form's sources the target, the first form whose every row the context admits taken |

### Relaxations

```mach
pub rec Relaxations {
    at:   *Relaxation;
    len:  u32;
    keys: masc.core.index.Index;
}
```

relaxations as a pointer to static relaxations and a count, with the index that finds one by the key of its row

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `masc.core.index.Index` | one entry per relaxation, under the key of the row it relaxes, whose row is the relaxation's place in `at` |

### Emitted

```mach
pub rec Emitted {
    row:    *masc.core.row.Row;
    values: [operand.MAX_OPERANDS]masc.core.operand.Value;
    marker: masc.core.operand.FixupKind;
    form:   masc.core.form.Form;
}
```

one instruction of an expansion

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row it encodes |
| `values` | `[operand.MAX_OPERANDS]masc.core.operand.Value` | its operand values, one per operand of the row |
| `marker` | `masc.core.operand.FixupKind` | the nameless marker fixup kind its span states beside it, operand.NO_FIXUP for none. a marker that names a symbol is an operand of its row, never this |
| `form` | `masc.core.form.Form` | its encoding form, PREFERRED for the set's preference |

### Expansion

```mach
pub rec Expansion {
    steps: [MAX_STEPS]Emitted;
    count: u32;
}
```

the instructions a relaxation or a pseudo instruction becomes

### Shorten

```mach
pub rec Shorten {
    context: ptr;
    shorter: fun(ptr, *masc.core.inst.Inst, *Emitted) bool;
}
```

how a step of a longer form that does not take the target is written shorter, as the builder writes an instruction
in the shortest form its view admits

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `ptr` | the caller's state, handed back to `shorter` |
| `shorter` | `fun(ptr, *masc.core.inst.Inst, *Emitted) bool` | the shorter form of an instruction into its out, answering whether it has one, nil to write every step as its form states it |

### Origin

```mach
pub rec Origin {
    of:     *Relaxation;
    target: u8;
    len:    usize;
}
```

the shorter instruction one instruction is the longer form of

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `*Relaxation` | the relaxation that grows the shorter one into it |
| `target` | `u8` | the operand of the longer one that takes the target |
| `len` | `usize` | how many bytes the shorter one takes |

## Functions

### start

```mach
pub fun start(e: *Emitted, r: *masc.core.row.Row, marker: masc.core.operand.FixupKind, f: masc.core.form.Form)
```

step `e` started as row `r` with marker `marker` in form `f`, every field but its values, which the caller writes. an
expansion is reused from one instruction to the next, so a step is only ever started whole

### find

```mach
pub fun find(all: Relaxations, r: *masc.core.row.Row) opt[*Relaxation]
```

the relaxation of row `r`, found by the row's key through the relaxations' index

### form_of

```mach
pub fun form_of(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, rx: *Relaxation) opt[*Steps]
```

the form of `rx` the context takes: its first whose every row the context admits, none when it admits none

### far

```mach
pub fun far(codec: *masc.core.dispatch.Codec, rx: *Relaxation, distance: i64, length: usize) bool
```

whether a target `distance` bytes from the start of an instruction of `rx`'s row is past the range of its relative operand

| Parameter | |
| :--- | :--- |
| `length` | the length of the instruction being relaxed, which the caller has from encoding it, since a set's lengths are the lengths of its encodings and no sum of field widths |

### expand

```mach
pub fun expand(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, rx: *Relaxation, from: *masc.core.inst.Inst, distance: opt[i64], shorten: Shorten, out: *Expansion, scratch: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) bool
```

the instructions `from` becomes under the form of `rx` the context takes, for a target `distance` bytes from its
start, each in the encoding form of `from`

| Parameter | |
| :--- | :--- |
| `ctx` | the context, whose form of `rx` is taken |
| `distance` | the target's distance, folded into the step that takes it, or none to leave that step the relaxed operand's value as given, a symbol the linker resolves |
| `shorten` | how a step that does not take the target is written shorter, AS_IS for as the form states it |
| `out` | the steps, each operand's value taken from the row relaxed, a fixed register or immediate, or the target |
| `scratch` | room to encode a step in, which is left as it was found |
| `fixups` | room for the fixups of that encoding, left as found |
| **returns** | whether the context takes a form, every source gave a value, every step encoded and the steps' lengths settled  a step's length is the length of its encoding, found by encoding it, and a target past the form is measured from those lengths, so a step written shorter moves it. the lengths are measured again until none changes, within a round per step and one more, or the form is refused. a step whose own length depends on its target, as x86's rel8 and rel32 do, is not settled here: the encoding is measured with the target zero, and the relaxation's layout loop, which repeats until no length changes, owns that. |

### target_step

```mach
pub fun target_step(form: *Steps) u32
```

the step of `form` that takes the target

### grown

```mach
pub fun grown(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, all: Relaxations, ins: *masc.core.inst.Inst, levels: u32, distance: opt[i64], shorten: Shorten, out: *Expansion, target: *u32, scratch: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) opt[str]
```

the form `ins` takes after `levels` of the set's relaxations, each a relaxation of the single step the level before
became, into `out`, with the index of the step that takes the target in `target`

| Parameter | |
| :--- | :--- |
| `all` | the set's relaxations |
| `distance` | the target's distance from the start of `ins`, folded into the step that takes it, or none to leave it the relaxed operand's value as given |
| **returns** | none, or why it was refused: CHAIN for a level past one that became several steps, REFUSE for a row with no relaxation or a form `expand` refuses |

### reaches

```mach
pub fun reaches(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, all: Relaxations, out: *Expansion, target: u32, reach: opt[i64], scratch: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) opt[bool]
```

whether step `target` of the form `out` reaches a target `reach` bytes from the form's start, none for a target
only the linker knows: it does when its row has no relaxation, or its relaxed operand holds no symbol, or the target
is known and in range. a symbol only the linker knows is out of reach, so a branch to it grows as far as its
relaxations go. none is answered when a step does not encode

### length

```mach
pub fun length(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, out: *Expansion, scratch: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) opt[usize]
```

how many bytes the steps of `out` take together, none when one does not encode

| Parameter | |
| :--- | :--- |
| `scratch` | room to encode a step in, which is left as it was found |
| `fixups` | room for the fixups of that encoding, left as found |

### origin

```mach
pub fun origin(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, all: Relaxations, ins: *masc.core.inst.Inst, scratch: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) opt[Origin]
```

the shorter instruction that `ins` is the whole longer form of under the context, none for one no relaxation makes, one
whose operands the shorter row does not take, or one that is a step of several

| Parameter | |
| :--- | :--- |
| `scratch` | room to encode the shorter instruction in, which is left as it was found |
| `fixups` | room for the fixups of that encoding, left as found |

### depth

```mach
pub fun depth(all: Relaxations, codec: *masc.core.dispatch.Codec, r: *masc.core.row.Row) u32
```

how many relaxations row `r` can grow by in any context, following the step of each form that takes the target, the
deepest of them, which the set's check bounds by refusing a chain that does not end

