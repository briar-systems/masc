[masc](../README.md) / [core](README.md) / **row**

# masc.core.row

the row schema every instruction set fills in

a row is one encoding of one instruction: its mnemonic, its operands, its
encoding as fields, and the extensions it requires. a mnemonic with several
encodings, such as an x86 imm8 and imm32 form or a short and a near jump, is
several rows in preference order, so the builder chooses and relaxes by row
and the selection admits each by its requirement. rows are static literals,
validated once when their set registers.

a consumer names a row by its handle, the constant of the set's gen_row_index
its key's identifier spells, which holds the row's index among its codec's
rows: `at` gives the row, with no lookup by key at run time.

Source: [`src/core/row.mach`](../../../src/core/row.mach)

Uses types from [`masc.core.constraint`](constraint.md), [`masc.core.ct`](ct.md), [`masc.core.effect`](effect.md), [`masc.core.field`](field.md), [`masc.core.operand`](operand.md), [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Flags`](#flags) | `def` | what a row is for, as bits |
| [`Operands`](#operands) | `rec` | operands as a pointer to static operands and a count |
| [`Row`](#row) | `rec` | one encoding of one instruction |
| [`Rows`](#rows) | `rec` | rows as a pointer to static rows and a count |

| Functions | |
| :--- | :--- |
| [`of`](#of) | whether `r` is one of `rows`, the row its index names |
| [`at`](#at) | the row of `rows` at `index`, as a set's handle names it, nil past the last |
| [`narrow_of`](#narrow_of) | the operand of `r` that position `j` of its wider row takes, none for an optional operand of the wider row's own, which an instruction written in it leaves absent: the wider row's optional operands are its own while it has more operands left than `r` |
| [`access_role`](#access_role) | the static role of a memory access, including roles inherited from operands |
| [`accesses`](#accesses) | whether a declared memory access may use any of the requested roles |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DECODE_ONLY` | `Flags` | `0x1` |  |
| `HINT` | `Flags` | `0x2` |  |
| `CODE_SIZED` | `Flags` | `0x4` |  |
| `MAX_FIELDS` | `u32` | `32` | the most fields a row's encoding has |
| `NO_OPERANDS` | `Operands` | `Operands{...}` |  |
| `NO_ROWS` | `Rows` | `Rows{...}` |  |

## Types

### Flags

```mach
pub def Flags: u8
```

what a row is for, as bits

| Field | Type | |
| :--- | :--- | :--- |
| `DECODE_ONLY` |  | an encoding decode accepts and encode never writes, such as a redundant x86 form |
| `HINT` |  | a named hint carved out of a parent row's encodings, as risc-v's pause in fence or aarch64's yield in hint. it is more specific than its parent, so decode tries it first, and a selection that does not admit it decodes its bits as the parent, or refuses them where the parent excludes them |
| `CODE_SIZED` |  | a memory operand written with no size is as wide as the code, as x86's push, pop, near call and near jmp, whose operand size defaults to 64 bits in 64-bit code (Intel SDM 325462-093US Vol 1 3.6.1)  an alias is a spelling, and so a row of a set's syntax, never a row here |

### Operands

```mach
pub rec Operands {
    at:  *masc.core.operand.Operand;
    len: u32;
}
```

operands as a pointer to static operands and a count

### Row

```mach
pub rec Row {
    key:         str;
    mnemonic:    str;
    operands:    Operands;
    encoding:    masc.core.field.Fields;
    requires:    masc.core.requirement.Requirement;
    effect:      *masc.core.effect.Effect;
    ct:          *masc.core.ct.Class;
    constraints: masc.core.constraint.Constraints;
    flags:       Flags;
    index:       u32;
    wider:       *Row;
}
```

one encoding of one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | its name, unique within its set and stable: a saved text names the row by it, so it never depends on the row's place or on any other row, and a generator derives it from its source's own identifier for the encoding |
| `mnemonic` | `str` | the mnemonic it spells |
| `operands` | `Operands` | its operands in order |
| `encoding` | `masc.core.field.Fields` | its fields in stream order |
| `requires` | `masc.core.requirement.Requirement` | the alternatives of extensions a selection must hold, any one fully, to admit it |
| `effect` | `*masc.core.effect.Effect` | what it reads and writes beyond its operands |
| `ct` | `*masc.core.ct.Class` | its constant-time class |
| `constraints` | `masc.core.constraint.Constraints` | the register constraints on its operands, which reserve the forms whose operands share registers |
| `flags` | `Flags` | what it is for |
| `index` | `u32` | its place among its codec's rows, which the codec assigns and the check holds to its position, so a consumer reads a row's identity here and a row of another table never passes for one of the codec's |
| `wider` | `*Row` | the row of the same operands and timing that reaches registers past this row's ranges and computes the same bits for every operand with its own optional operands absent, as x86's evex form of a vex row reaches xmm16 to xmm31 and vmovdqa32's of vmovdqa, nil for none. its operands are this row's in order with optional operands of its own among them, which an instruction written in it leaves absent (`narrow_of`). its mnemonic may differ, it may require more than this row, and its encoding is its own, as evex scales a disp8 |

### Rows

```mach
pub rec Rows {
    at:  *Row;
    len: u32;
}
```

rows as a pointer to static rows and a count

## Functions

### of

```mach
pub fun of(rows: Rows, r: *Row) bool
```

whether `r` is one of `rows`, the row its index names

### at

```mach
pub fun at(rows: Rows, index: u32) *Row
```

the row of `rows` at `index`, as a set's handle names it, nil past the last

### narrow_of

```mach
pub fun narrow_of(r: *Row, j: u32) opt[u32]
```

the operand of `r` that position `j` of its wider row takes, none for an optional operand of the wider row's own,
which an instruction written in it leaves absent: the wider row's optional operands are its own while it has more
operands left than `r`

### access_role

```mach
pub fun access_role(r: *Row, a: *masc.core.effect.Access) masc.core.operand.Role
```

the static role of a memory access, including roles inherited from operands

### accesses

```mach
pub fun accesses(r: *Row, want: masc.core.operand.Role) bool
```

whether a declared memory access may use any of the requested roles

