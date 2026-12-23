[masc](../README.md) / [core](README.md) / **constraint**

# masc.core.constraint

the register constraints of a row's operands

some instructions reserve the forms whose operands share registers: an
output written before every input is read (an early clobber, as aarch64's
writeback pair loads, where rt must not be rn), two operands that must
differ (aarch64 ldp's rt and rt2), and register groups that must stay apart
(the risc-v vector rules). a row states them as one list, and the walks and
every consumer read it through `violated`, so the rule has one owner.

sharing is tested with register.overlap over footprints: the run of
consecutive registers of its class a value covers from the register it
names. how long a run is can depend on state the instruction does not hold,
as risc-v's vtype decides how many registers a vector group covers. a
consumer that knows that state states it as a `Grouping`, which `grouping`
builds from the state and the operands' spans. the walks know no such
state, so they test at `UNIT`, where a group whose length turns on state is
one register and a fixed span's covers what it states, as an even pair's
two. a form refused there is refused under every grouping: a longer group
only extends a run past the register its operand names, so the runs'
starts, and with them every overlap and every permit below, stay as `UNIT`
finds them. `touched_writes` reads the same footprints as the registers
an instruction reads and writes, and lists what each write leaves.

some rules turn on the operands' element widths, as risc-v's overlap rules
do, and a width can be the state's. where the grouping states no width and
the rule's answer turns on it, `violated` answers inexact for the values
that share the registers it concerns, so an undecided form never reads as
clear. a consumer that states a grouping is told as well when its grouping
does not admit a group: one running past the last register of its class, or
one of several registers named off their alignment, which the walks, knowing
no lengths, never refuse.

Source: [`src/core/constraint.mach`](../../../src/core/constraint.mach)

Uses types from [`masc.core.effect`](effect.md), [`masc.core.operand`](operand.md), [`masc.core.query`](query.md), [`masc.core.register`](register.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `def` | which registers of an operand's value a side names |
| [`Side`](#side) | `rec` | the registers of one operand a constraint names, each value covering the fields of its operand's register shape |
| [`Sides`](#sides) | `rec` | sides as a pointer to static sides and a count |
| [`Against`](#against) | `tag` | what a constraint keeps its side apart from |
| [`Permit`](#permit) | `def` | the overlap a constraint permits between its side and the registers it is kept from |
| [`Constraint`](#constraint) | `rec` | one constraint of a row |
| [`Constraints`](#constraints) | `rec` | constraints as a pointer to static constraints and a count |
| [`Grouping`](#grouping) | `rec` | how many registers each operand's groups cover, and the element width, under state the instruction does not hold |
| [`Roles`](#roles) | `rec` | the role each operand plays in one instruction, as the walks read them: its own, or resolved under a configuration |
| [`State`](#state) | `rec` | state a vector instruction's groups follow, as risc-v's vtype, and the bounds of the groups it forms |
| [`Grouped`](#grouped) | `tag` | what `grouping` builds of a row's operands under a state |
| [`Verdict`](#verdict) | `tag` | what `violated` finds of an instruction's operand values under a grouping |

| Functions | |
| :--- | :--- |
| [`own_roles`](#own_roles) | the roles of the first `count` operands `operands` states themselves under the context `ctx`, the walks' roles where no configuration state resolves them |
| [`unheld`](#unheld) | the part of operand `o`'s role that holds only under a state the context `ctx` does not admit, NONE where it admits every part |
| [`role_under`](#role_under) | the role of operand `o` under the context `ctx`: its role less the part that holds only under a state the context does not admit, as an aarch64 fabs's destination, written and not read where FPCR.NEP is clear |
| [`covers`](#covers) | how many registers one value of operand `op` covers under `g`: its register shape's fields times the registers of a group, a fixed span's included |
| [`group_class`](#group_class) | the class one value of register operand `op` is under `g`, the class an allocator takes one virtual of: the operand's tuple class where it admits one, as vmv2r.v's group of 2, and else its first class where a value covers one register or less, as a vector group under lmul 1 or a fractional one, and else the tuple class of the registers it covers at the step of one of its groups, as vadd.vv's lmul 4 group under m4, one value by significance, or vlseg3e32.v's 3 fields of 2 registers under e32 m2 at a step of 2, each field its own value, apart |
| [`violated`](#violated) | what the instruction whose operands are `operands` and effect `e`, holding `values`, finds of `cs` under `g`: the first constraint it breaks, else the first operand a stated group of which the grouping does not admit, else the first constraint it may break, else clear |
| [`state_of`](#state_of) | the register of `file` the id operand `o` names holding `id`, none when its shape names no state class or the class has no row of that number |
| [`touched_writes`](#touched_writes) | the registers the instruction whose operands are `operands` and effect `e`, holding `values`, reads and writes under `g`: every register of each register operand's groups by its role, so a pair's operand touches the pair and both of its members, a memory operand's base, index and segment read and a writeback's base written, and the registers no operand names, as `query.implicit` finds them |
| [`grouping`](#grouping-1) | the grouping of the `count` operands `operands` under state `s`: each register operand's groups by its span, every other operand's one register, and the state's element width |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WHOLE` | `Part` | `0` |  |
| `BASE` | `Part` | `1` |  |
| `INDEX` | `Part` | `2` |  |
| `NO_SIDES` | `Sides` | `Sides{...}` |  |
| `DISJOINT` | `Permit` | `0` |  |
| `BY_WIDTHS` | `Permit` | `1` |  |
| `SAME_WIDTH` | `Permit` | `2` |  |
| `NO_CONSTRAINTS` | `Constraints` | `Constraints{...}` |  |
| `UNIT` | `Grouping` | `Grouping{...}` | no group's length stated and no element width, the grouping the walks test at: a group of a fixed span covers what it states, and every other one register |

## Types

### Part

```mach
pub def Part: u8
```

which registers of an operand's value a side names

| Field | Type | |
| :--- | :--- | :--- |
| `WHOLE` |  | the register a register operand holds, or every member of a register list |
| `BASE` |  | the base of a memory operand, as aarch64's rn under writeback |
| `INDEX` |  | the index of a memory operand, as the vsib index of an x86 gather |

### Side

```mach
pub rec Side {
    operand: u8;
    part:    Part;
}
```

the registers of one operand a constraint names, each value covering the fields of its operand's register shape

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand |
| `part` | `Part` | which of its value's registers |

### Sides

```mach
pub rec Sides {
    at:  *Side;
    len: u32;
}
```

sides as a pointer to static sides and a count

### Against

```mach
pub tag Against: u8 {
    sides: Sides;
    inputs;
    register: u32;
}
```

what a constraint keeps its side apart from

| Case | Payload | |
| :--- | :--- | :--- |
| `sides` | `Sides` | the registers of these operands, as ldp's rt2 apart from rt |
| `inputs` |  | every register the instruction reads, but the side's own operand's: the register operands it reads, the base and index of every memory operand, whose address it reads whatever it does with the memory, and the registers it reads that no operand names, its effect's implicit reads. an early clobber |
| `register` | `u32` | the register at this row of the file, as risc-v's v0 mask |

### Permit

```mach
pub def Permit: u8
```

the overlap a constraint permits between its side and the registers it is kept from

| Field | Type | |
| :--- | :--- | :--- |
| `DISJOINT` |  | none |
| `BY_WIDTHS` |  | the side's group is written and the others read, and it may overlap one as their element widths allow, the rule of risc-v's "Vector Operands": always when the widths are equal, from the lowest register of both when the side's are the narrower, and in the highest register of both when they are the wider and the read group covers at least one whole register |
| `SAME_WIDTH` |  | the side's group and the others are read, and it may share registers with one only when their element widths are equal, as risc-v reserves a register read at two widths  BY_WIDTHS and SAME_WIDTH are read only between whole register operands, each stating its element width, and BY_WIDTHS only between groups of one field |

### Constraint

```mach
pub rec Constraint {
    side:    Side;
    against: Against;
    permit:  Permit;
    when:    masc.core.effect.Terms;
}
```

one constraint of a row

| Field | Type | |
| :--- | :--- | :--- |
| `side` | `Side` | the registers kept apart |
| `against` | `Against` | what they are kept apart from |
| `permit` | `Permit` | the overlap allowed nonetheless |
| `when` | `masc.core.effect.Terms` | the operand values under which it holds, every one, effect.NO_TERMS for any values, as risc-v's mask rule holding only when the mask operand is v0.t |

### Constraints

```mach
pub rec Constraints {
    at:  *Constraint;
    len: u32;
}
```

constraints as a pointer to static constraints and a count

### Grouping

```mach
pub rec Grouping {
    lengths: [operand.MAX_OPERANDS]i8;
    len:     u32;
    element: u16;
    least:   u16;
}
```

how many registers each operand's groups cover, and the element width, under state the instruction does not hold

| Field | Type | |
| :--- | :--- | :--- |
| `lengths` | `[operand.MAX_OPERANDS]i8` | one per operand a row can have, the registers of one group as a power of two exponent, negative for a group within one register, as a risc-v vector group under a fractional emul |
| `len` | `u32` | how many operands' lengths it states. an operand past them covers its fixed span's registers a group, one else |
| `element` | `u16` | the element width the state sets, in bits, 0 when the grouping states none |
| `least` | `u16` | the narrowest element width the state may set, in bits, read where `element` is 0, 0 for none, as risc-v's SEW is never below 8, so a mask's width of 1 is apart from the state's whatever it is |

### Roles

```mach
pub rec Roles {
    at: [operand.MAX_OPERANDS]masc.core.operand.Role;
}
```

the role each operand plays in one instruction, as the walks read them: its own, or resolved under a configuration

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[operand.MAX_OPERANDS]masc.core.operand.Role` | one per operand a row can have, an operand past the row's count holding what the struct starts with |

### State

```mach
pub rec State {
    element:    u16;
    multiplier: i8;
    least:      i8;
    most:       i8;
    narrowest:  u16;
    widest:     u16;
    length:     u32;
}
```

state a vector instruction's groups follow, as risc-v's vtype, and the bounds of the groups it forms

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `u16` | the element width it sets, in bits, as SEW |
| `multiplier` | `i8` | the registers a group of elements of that width covers, as a power of two exponent, as LMUL |
| `least` | `i8` | the fewest registers a scaled group may cover, as an exponent, as risc-v's 1/8 |
| `most` | `i8` | the most registers one operand's groups may cover together, as an exponent, as risc-v's 8 |
| `narrowest` | `u16` | the narrowest element width a group but a packed one may hold, in bits |
| `widest` | `u16` | the widest, as risc-v's ELEN |
| `length` | `u32` | the bits one register holds, as risc-v's VLEN, the least the implementation may have where it is not fixed, so a group of elements covers the most registers it may. 0 where the state states none |

### Grouped

```mach
pub tag Grouped: u8 {
    grouping: Grouping;
    reserved: u8;
    state;
    needs: u8;
}
```

what `grouping` builds of a row's operands under a state

| Case | Payload | |
| :--- | :--- | :--- |
| `grouping` | `Grouping` | the lengths, every operand's stated |
| `reserved` | `u8` | the first operand whose groups the state cannot form: an element width outside the state's bounds, a group shorter than the least or groups longer together than the most, as a risc-v widening destination at LMUL 8 |
| `state` |  | the state lies outside its own bounds, or its element width is no power of two |
| `needs` | `u8` | no state was given and the first operand whose groups turn on one, by a scaled or packed span or an element width of the state's, is this one. the consumer's test that a row needs a state |

### Verdict

```mach
pub tag Verdict: u8 {
    clear;
    broken:  *Constraint;
    outside: u8;
    inexact: *Constraint;
}
```

what `violated` finds of an instruction's operand values under a grouping

| Case | Payload | |
| :--- | :--- | :--- |
| `clear` |  | every constraint holds and the grouping admits every stated group |
| `broken` | `*Constraint` | the first constraint the values break whatever the state |
| `outside` | `u8` | the first operand whose register group the grouping does not admit, where it states the operand's length: a group running past the last register of its class, or a group of 2^n registers, n > 0, whose first register's number is no multiple of 2^n, as risc-v reserves a vector group off its EMUL. a packed group, within one register, is never off its alignment |
| `inexact` | `*Constraint` | the first constraint the values may break, nothing being broken or outside: its answer turns on an element width or a length the grouping does not state, so state no operand holds decides whether the form is reserved |

## Functions

### own_roles

```mach
pub fun own_roles(operands: *masc.core.operand.Operand, count: u32, ctx: *masc.core.state.Context) Roles
```

the roles of the first `count` operands `operands` states themselves under the context `ctx`, the walks' roles where
no configuration state resolves them

### unheld

```mach
pub fun unheld(o: *masc.core.operand.Operand, ctx: *masc.core.state.Context) masc.core.operand.Role
```

the part of operand `o`'s role that holds only under a state the context `ctx` does not admit, NONE where it admits
every part

### role_under

```mach
pub fun role_under(o: *masc.core.operand.Operand, ctx: *masc.core.state.Context) masc.core.operand.Role
```

the role of operand `o` under the context `ctx`: its role less the part that holds only under a state the context
does not admit, as an aarch64 fabs's destination, written and not read where FPCR.NEP is clear

### covers

```mach
pub fun covers(operands: *masc.core.operand.Operand, op: u8, g: Grouping) u32
```

how many registers one value of operand `op` covers under `g`: its register shape's fields times the registers of a
group, a fixed span's included. an operand of no register shape covers one

### group_class

```mach
pub fun group_class(file: *masc.core.register.File, operands: *masc.core.operand.Operand, op: u8, g: Grouping) opt[u16]
```

the class one value of register operand `op` is under `g`, the class an allocator takes one virtual of: the
operand's tuple class where it admits one, as vmv2r.v's group of 2, and else its first class where a value covers one
register or less, as a vector group under lmul 1 or a fractional one, and else the tuple class of the registers it
covers at the step of one of its groups, as vadd.vv's lmul 4 group under m4, one value by significance, or
vlseg3e32.v's 3 fields of 2 registers under e32 m2 at a step of 2, each field its own value, apart. none for an operand of no register shape, of several classes covering more
than one register, or whose tuples the file has no class of. a consumer names the tuple to an operand of single
registers by its first member, register.member(file, tuple, 0), as the operand admits the registers alone

### violated

```mach
pub fun violated(file: *masc.core.register.File, cs: Constraints, operands: *masc.core.operand.Operand, e: *masc.core.effect.Effect, values: masc.core.operand.Values, g: Grouping) Verdict
```

what the instruction whose operands are `operands` and effect `e`, holding `values`, finds of `cs` under `g`: the
first constraint it breaks, else the first operand a stated group of which the grouping does not admit, else the first
constraint it may break, else clear. a consumer that has not chosen an operand's value yet leaves it none: a
constraint holding under some value of it then holds, and an early clobber stays clear of every register some value
reads implicitly. check guarantees each constraint names operands the row has, of a kind its part reads, and a
register of the file

### state_of

```mach
pub fun state_of(file: *masc.core.register.File, o: *masc.core.operand.Operand, id: u32) opt[masc.core.register.Id]
```

the register of `file` the id operand `o` names holding `id`, none when its shape names no state class or the class
has no row of that number

### touched_writes

```mach
pub fun touched_writes(file: *masc.core.register.File, operands: *masc.core.operand.Operand, e: *masc.core.effect.Effect, values: masc.core.operand.Values, g: Grouping, roles: Roles, read: *u64, written: *u64, out: *std.collections.vector.Vector[masc.core.effect.Written]) res[masc.core.query.Answer[bool], std.allocator.Error]
```

the registers the instruction whose operands are `operands` and effect `e`, holding `values`, reads and writes under
`g`: every register of each register operand's groups by its role, so a pair's operand touches the pair and both of
its members, a memory operand's base, index and segment read and a writeback's base written, and the registers no
operand names, as `query.implicit` finds them. `read` and `written` each hold effect.words(file) words, which it
overwrites. an operand whose value is none touches nothing. written holds only what the values certainly write, an
operand's write of a register the file flags ZERO being none, and a write that may keep any of a register's old value
is in read too, the contract of effect.Touched, so a reader takes read as live in and written as a kill and a
definition.

every write it makes is appended to `out` with what it leaves, from the same walk of the operands: the registers no
operand names first, as the effect's writes state them, then every register of each written operand's groups by the
operand's write and a writeback's base as its row states. a register the file flags ZERO is left out

| Parameter | |
| :--- | :--- |
| **returns** | the answer, undecided when an operand with no known value leaves `query.implicit` undecided and `read`, `written` and `out` then left as they were, or the allocator's refusal with `out` holding what it held and some of the writes |

### grouping

```mach
pub fun grouping(operands: *masc.core.operand.Operand, count: u32, s: opt[State]) Grouped
```

the grouping of the `count` operands `operands` under state `s`: each register operand's groups by its span, every
other operand's one register, and the state's element width. with no state it is the grouping of a row whose spans
are all fixed or counted in elements and whose element widths none is the state's, else Grouped.needs names the
first operand that turns on one. check guarantees a row has at most operand.MAX_OPERANDS operands and no scaled span reads a chosen width

