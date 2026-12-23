[masc](../README.md) / [core](README.md) / **query**

# masc.core.query

the queries over a row's effect given its operand values: where control goes, how it orders memory, an operand's
role, the registers it touches, a fixed register, an address's relation to a register

the effect record (`masc.core.effect`) states what a row does under rules on its operands, and a query reads those
rules against the values an instruction gives. each answers decided or undecided with the reason, never a guess:
an operand with no value yet, an effect no value decides, configuration state the query was not told, or a vector
length the implementation chooses. the footprint (`masc.core.footprint`) is made of these.

Source: [`src/core/query.mach`](../../../src/core/query.mach)

Uses types from [`masc.core.effect`](effect.md), [`masc.core.operand`](operand.md), [`masc.core.register`](register.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pending`](#pending) | `rec` | the rule a query over operand values cannot decide, and the operand left open |
| [`Undecided`](#undecided) | `tag` | why a query gives no answer |
| [`Answer`](#answer) | `tag` | what a query over operand values answers, decided only when every rule that may hold is decided |
| [`Ends`](#ends) | `rec` | the registers a relation writes and reads under its operand values, as x0, x0 and x1 of aarch64's `ld1 {v0.4s}, [x0], x1` |
| [`SelfConstant`](#selfconstant) | `rec` | the operands of a relation that writes a constant independent of what it reads when `from` and `with` name the same register, as `pxor x, x`, `vpxor x, x, x`, `sub r, r` or `pcmpeqd x, x` |

| Functions | |
| :--- | :--- |
| [`known`](#known) | whether the value of the operand `term` tests is known: given, not a symbol, whose value is fixed only once it resolves, and not none for an operand that always takes one |
| [`meets`](#meets) | whether every one of `terms` holds over the operand values of an instruction, every value they test known |
| [`control`](#control) | the control transfer of the instruction whose operands are `operands` and operand values `values`: the effect's one rule whose terms all hold, else the effect's own when every rule is false, else undecided naming the first rule an operand with no known value leaves open |
| [`order`](#order) | the order of an instruction of effect `e` holding operand values `values`: the effect's own, each ordering whose operand's value meets it joined in, its orderings then none |
| [`role`](#role) | the role of operand `at` of the instruction whose operands are `operands`, effect `e` and operand values `values`, under the configuration state `state` in force, by its bits, none when it is not known: the role of the effect's one role rule of that operand that holds, else the operand's own when every such rule is false, else undecided naming the first rule an operand with no known value leaves open, or as configured when a rule tests a state the query was not given |
| [`implicit`](#implicit) | the registers no operand names that the instruction whose operands are `operands` and operand values `values` reads and writes: the effect's one register rule whose terms all hold, else the effect's own when every rule is false, else undecided naming the first rule an operand with no known value leaves open, and undecided as opaque for registers no operand value decides |
| [`may`](#may) | the registers no operand names that some instruction of the effect's row reads and writes, for a reader with no operand values, as a constant-time walk or a clobber list |
| [`must`](#must) | the registers no operand names that every instruction of the effect's row reads and writes, for a reader that needs a definite write, as a liveness kill |
| [`fixed`](#fixed) | the register operand `op` must be, none when it is not fixed |
| [`register_held`](#register_held) | the register operand `op` holds among `values`, register.NONE when it holds none |
| [`unshifted`](#unshifted) | whether offset `o` adds its addend unshifted under operand values `values`: it names no shift operand, or one holding 0, as aarch64's add of a :lo12: with its optional `lsl #12` left out |
| [`number_held`](#number_held) | the number operand `op` holds among `values`, an immediate's value or an enumerant's |
| [`affine`](#affine) | relation `r` of an instruction over `file` under its operand values, none where they give no number: an operand holding no value or a symbol, an address with an index, a symbol or a mode other than OFFSET, a shift past the register's bits, an addend an operand holds, or a member of Holds this reads as stating nothing |
| [`numbered`](#numbered) | the number relation `r` leaves its register holding under operand values `values`, as an affine relation from no register: an immediate's or a fixed one, none where it states no number or its operand holds no number |
| [`applies`](#applies) | whether offset `o` holds under operand values `values`: it names no condition, or its operand holds the value named |
| [`shift_bits`](#shift_bits) | the bits offset `o` shifts its addend left by under operand values `values`, none where its shift operand holds no number or one shifting past the register's bits |
| [`combine`](#combine) | the number combined relation `c` leaves its register holding where the register it reads holds the number `from`, under operand values `values`, none where an operand it names holds no number or one shifting past the register's bits |
| [`ends`](#ends-1) | the registers relation `r` of an instruction over `file` writes and reads under operand values `values`, for an offset or a combined relation, none where it states neither, an offset's condition does not hold, or the register written or the one it starts from is no register the operands or the file give |
| [`self_constant`](#self_constant) | the operand indices of relation `r` when it leaves a constant independent of what it reads if `from` and `with` name the same register under operand values `values`, none for any other relation |

---

## Types

### Pending

```mach
pub rec Pending {
    rule:    u32;
    operand: u8;
}
```

the rule a query over operand values cannot decide, and the operand left open

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `u32` | the position of the first rule no term of which is false but one tests an operand whose value is not known |
| `operand` | `u8` | the operand that term tests |

### Undecided

```mach
pub tag Undecided: u8 {
    open: Pending;
    opaque;
    configured: u8;
    reserved:   u8;
    scaled:     u8;
}
```

why a query gives no answer

| Case | Payload | |
| :--- | :--- | :--- |
| `open` | `Pending` | a rule is left open, since an operand it tests has no known value yet, as a register operand before allocation or an immediate holding a symbol before it resolves |
| `opaque` |  | no operand value decides it, as the registers of an encoding stated with no row's facts (`Opaque`) |
| `configured` | `u8` | what this operand covers or how it is used turns on configuration state the query was not given, as a risc-v vector operand's groups or its destination's role on vtype (`masc.core.config`) |
| `reserved` | `u8` | the configuration state the query was given cannot form this operand's groups, so no instruction of those values runs under it |
| `scaled` | `u8` | the multiplier of a quantity the context leaves to the implementation decides it, the slot that binds it named, as an sve register's width under no fixed vector length |

### Answer

```mach
pub tag Answer[T]: u8 {
    decided:   T;
    undecided: Undecided;
}
```

what a query over operand values answers, decided only when every rule that may hold is decided

| Case | Payload | |
| :--- | :--- | :--- |
| `decided` | `T` | the answer |
| `undecided` | `Undecided` | why it is not |

### Ends

```mach
pub rec Ends {
    to:    masc.core.register.Id;
    from:  masc.core.register.Id;
    added: masc.core.register.Id;
}
```

the registers a relation writes and reads under its operand values, as x0, x0 and x1 of aarch64's
`ld1 {v0.4s}, [x0], x1`

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `masc.core.register.Id` | the register written |
| `from` | `masc.core.register.Id` | the register it starts from |
| `added` | `masc.core.register.Id` | the register an operand it adds holds, register.NONE for none |

### SelfConstant

```mach
pub rec SelfConstant {
    to:   u8;
    from: u8;
    with: u8;
}
```

the operands of a relation that writes a constant independent of what it reads when `from` and `with` name the same
register, as `pxor x, x`, `vpxor x, x, x`, `sub r, r` or `pcmpeqd x, x`

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `u8` | the register operand written |
| `from` | `u8` | the first register operand read |
| `with` | `u8` | the second register operand read |

## Functions

### known

```mach
pub fun known(operands: *masc.core.operand.Operand, values: masc.core.operand.Values, term: *masc.core.effect.Term) bool
```

whether the value of the operand `term` tests is known: given, not a symbol, whose value is fixed only once it
resolves, and not none for an operand that always takes one. an optional operand whose value is none is absent,
which is a value

### meets

```mach
pub fun meets(file: *masc.core.register.File, terms: masc.core.effect.Terms, values: masc.core.operand.Values) bool
```

whether every one of `terms` holds over the operand values of an instruction, every value they test known

### control

```mach
pub fun control(file: *masc.core.register.File, operands: *masc.core.operand.Operand, e: *masc.core.effect.Effect, values: masc.core.operand.Values) Answer[masc.core.effect.Control]
```

the control transfer of the instruction whose operands are `operands` and operand values `values`: the effect's one
rule whose terms all hold, else the effect's own when every rule is false, else undecided naming the first rule an
operand with no known value leaves open

### order

```mach
pub fun order(e: *masc.core.effect.Effect, values: masc.core.operand.Values) Answer[masc.core.effect.Order]
```

the order of an instruction of effect `e` holding operand values `values`: the effect's own, each
ordering whose operand's value meets it joined in, its orderings then none. undecided naming the first ordering's
operand whose value is not known, as one a symbol or a consumer's placement leaves open

### role

```mach
pub fun role(file: *masc.core.register.File, operands: *masc.core.operand.Operand, e: *masc.core.effect.Effect, at: u8, state: opt[u64], values: masc.core.operand.Values) Answer[masc.core.operand.Role]
```

the role of operand `at` of the instruction whose operands are `operands`, effect `e` and operand values `values`,
under the configuration state `state` in force, by its bits, none when it is not known: the role of the effect's
one role rule of that operand that holds, else the operand's own when every such rule is false, else undecided
naming the first rule an operand with no known value leaves open, or as configured when a rule tests a state the
query was not given. an undecided reader reads the operand's own role, which holds under every state and value

### implicit

```mach
pub fun implicit(file: *masc.core.register.File, operands: *masc.core.operand.Operand, e: *masc.core.effect.Effect, values: masc.core.operand.Values) Answer[masc.core.effect.Touched]
```

the registers no operand names that the instruction whose operands are `operands` and operand values `values`
reads and writes: the effect's one register rule whose terms all hold, else the effect's own when every rule is
false, else undecided naming the first rule an operand with no known value leaves open, and undecided as opaque for
registers no operand value decides

### may

```mach
pub fun may(e: *masc.core.effect.Effect) masc.core.effect.Touched
```

the registers no operand names that some instruction of the effect's row
reads and writes, for a reader with no operand values, as a constant-time walk
or a clobber list

### must

```mach
pub fun must(e: *masc.core.effect.Effect) masc.core.effect.Touched
```

the registers no operand names that every instruction of the effect's row
reads and writes, for a reader that needs a definite write, as a liveness kill

### fixed

```mach
pub fun fixed(file: *masc.core.register.File, e: *masc.core.effect.Effect, op: u8) opt[masc.core.register.Id]
```

the register operand `op` must be, none when it is not fixed

### register_held

```mach
pub fun register_held(values: masc.core.operand.Values, op: u8) masc.core.register.Id
```

the register operand `op` holds among `values`, register.NONE when it holds none

### unshifted

```mach
pub fun unshifted(o: *masc.core.effect.Offset, values: masc.core.operand.Values) bool
```

whether offset `o` adds its addend unshifted under operand values `values`: it names no shift operand, or one holding
0, as aarch64's add of a :lo12: with its optional `lsl #12` left out

### number_held

```mach
pub fun number_held(values: masc.core.operand.Values, op: u8) opt[i64]
```

the number operand `op` holds among `values`, an immediate's value or an enumerant's

### affine

```mach
pub fun affine(file: *masc.core.register.File, r: *masc.core.effect.Relation, values: masc.core.operand.Values) opt[masc.core.effect.Affine]
```

relation `r` of an instruction over `file` under its operand values, none where they give no number: an operand
holding no value or a symbol, an address with an index, a symbol or a mode other than OFFSET, a shift past the
register's bits, an addend an operand holds, or a member of Holds this reads as stating nothing

### numbered

```mach
pub fun numbered(file: *masc.core.register.File, r: *masc.core.effect.Relation, values: masc.core.operand.Values) opt[masc.core.effect.Affine]
```

the number relation `r` leaves its register holding under operand values `values`, as an affine relation from no
register: an immediate's or a fixed one, none where it states no number or its operand holds no number

### applies

```mach
pub fun applies(o: *masc.core.effect.Offset, values: masc.core.operand.Values) bool
```

whether offset `o` holds under operand values `values`: it names no condition, or its operand holds the value named

### shift_bits

```mach
pub fun shift_bits(o: *masc.core.effect.Offset, values: masc.core.operand.Values) opt[u64]
```

the bits offset `o` shifts its addend left by under operand values `values`, none where its shift operand holds no
number or one shifting past the register's bits

### combine

```mach
pub fun combine(c: *masc.core.effect.Combined, values: masc.core.operand.Values, from: i64) opt[i64]
```

the number combined relation `c` leaves its register holding where the register it reads holds the number `from`,
under operand values `values`, none where an operand it names holds no number or one shifting past the register's bits

### ends

```mach
pub fun ends(file: *masc.core.register.File, r: *masc.core.effect.Relation, values: masc.core.operand.Values) opt[Ends]
```

the registers relation `r` of an instruction over `file` writes and reads under operand values `values`, for an offset
or a combined relation, none where it states neither, an offset's condition does not hold, or the register written or
the one it starts from is no register the operands or the file give

### self_constant

```mach
pub fun self_constant(r: *masc.core.effect.Relation, values: masc.core.operand.Values) opt[SelfConstant]
```

the operand indices of relation `r` when it leaves a constant independent of what it reads if `from` and `with` name
the same register under operand values `values`, none for any other relation

