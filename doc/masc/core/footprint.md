[masc](../README.md) / [core](README.md) / **footprint**

# masc.core.footprint

the footprint of an instruction: every register, flag, access, order, stack change and transfer it makes, the one
query an allocator asks

a consumer that places values in registers asks one question of an
instruction with its operand values: what it reads, what it writes and what
each write leaves, what it leaves unspecified, what memory it touches and
how it orders the accesses around it, what it does to the stack pointer and
where control goes, and of a typed stream's
instruction what it pops and pushes, the index space entries it reads and
writes and the blocks it opens or closes. `of` answers it whole,
from the row's operands and roles, its effect and its rules, and the
configuration state where an operand's groups turn on one. the walks'
queries it is made of stay their own: `query.implicit`, `may` and `must`,
and `constraint.touched_writes` and `covers`.

it is shaped against its hardest members: an x86 sub-register write that
zeroes or keeps the rest of its register, aarch64 `w` writes zeroing their
`x` and scalable `z` registers holding `b` to `q`, risc-v vector groups
whose length vtype sets, and the pairs of a tuple class, as risc-v amocas.q's
or x86 cmpxchg16b's rdx:rax, which name both of their members. every query
answers decided or undecided with the reason, never a guess: an operand
with no value yet, an effect no value decides, configuration state the
query was not told, or a vector length the implementation chooses.

Source: [`src/core/footprint.mach`](../../../src/core/footprint.mach)

Uses types from [`masc.core.config`](config.md), [`masc.core.constraint`](constraint.md), [`masc.core.effect`](effect.md), [`masc.core.operand`](operand.md), [`masc.core.query`](query.md), [`masc.core.register`](register.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Footprint`](#footprint) | `rec` | what an instruction holding operand values does, in storage the footprint owns and `of` refills |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a footprint over `file` holding nothing, its sets sized to the file once, which `dnit` gives back |
| [`dnit`](#dnit) | everything `fp` holds given back |
| [`of`](#of) | the footprint of an instruction of row `r` of `file` holding `values` under the context `ctx`, its operands' groups as the configuration `cfg` forms them, filled into `fp`, which is over the same file |
| [`kills`](#kills) | whether the instruction `fp` is the footprint of leaves no bit of register `other` holding its old value, as `kills_of` decides from its parts |
| [`kills_of`](#kills_of) | whether an instruction leaves no bit of register `other` of `file` holding its old value, from the parts of its footprint: the words of its clobbers, its flags and its `count` writes at `writes` |
| [`covers`](#covers) | how many registers one value of operand `op` of row `r` covers under configuration `cfg` and the context `ctx` |

---

## Types

### Footprint

```mach
pub rec Footprint {
    file:      *masc.core.register.File;
    reads:     std.collections.vector.Vector[u64];
    written:   std.collections.vector.Vector[u64];
    writes:    std.collections.vector.Vector[masc.core.effect.Written];
    clobbers:  std.collections.vector.Vector[u64];
    flags:     masc.core.effect.Flags;
    memory:    masc.core.effect.Accesses;
    stack:     masc.core.effect.Stack;
    control:   masc.core.effect.Control;
    transfers: masc.core.effect.Transfers;
    call:      masc.core.effect.Target;
    signature: masc.core.effect.Signature;
    entries:   masc.core.effect.Entries;
    structure: masc.core.effect.Structure;
    order:     masc.core.effect.Order;
    roles:     masc.core.constraint.Roles;
}
```

what an instruction holding operand values does, in storage the footprint owns and `of` refills

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `*masc.core.register.File` | the register file its sets are over |
| `reads` | `std.collections.vector.Vector[u64]` | the registers and flags it reads, a write that may keep any of a register's old value included, one bit per row of the file |
| `written` | `std.collections.vector.Vector[u64]` | the registers and flags it writes, one bit per row |
| `writes` | `std.collections.vector.Vector[masc.core.effect.Written]` | each register it writes and what the write leaves, as `extend`, `result` and `above` state it |
| `clobbers` | `std.collections.vector.Vector[u64]` | the flags it leaves unspecified, which hold no value after it, one bit per row |
| `flags` | `masc.core.effect.Flags` | the flags its effect states it reads, leaves defined, unspecified and as they were |
| `memory` | `masc.core.effect.Accesses` | the accesses its operands do not state whole |
| `stack` | `masc.core.effect.Stack` | what it does to the stack pointer |
| `control` | `masc.core.effect.Control` | where control goes after it |
| `transfers` | `masc.core.effect.Transfers` | every kind of transfer it makes, control's among them, so a block that leaves and on its way calls or traps states each, which control alone states one of |
| `call` | `masc.core.effect.Target` | the target of the calls it makes, INDIRECT when any is, UNTARGETED when it makes none |
| `signature` | `masc.core.effect.Signature` | what it takes from and leaves on a typed stream's operand stack, which the set's stream hooks resolve |
| `entries` | `masc.core.effect.Entries` | the index space entries of a typed stream it reads and writes through its operands |
| `structure` | `masc.core.effect.Structure` | what it does to a typed stream's structured blocks |
| `order` | `masc.core.effect.Order` | how it orders the memory accesses around it, its orderings resolved by its operand values |
| `roles` | `masc.core.constraint.Roles` | the role of each operand, its role rules resolved by its operand values (`resolved`) |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, file: *masc.core.register.File) res[Footprint, std.allocator.Error]
```

a footprint over `file` holding nothing, its sets sized to the file once, which `dnit` gives back

### dnit

```mach
pub fun dnit(fp: *Footprint)
```

everything `fp` holds given back

### of

```mach
pub fun of(fp: *Footprint, r: *masc.core.row.Row, values: masc.core.operand.Values, ctx: *masc.core.state.Context, cfg: masc.core.config.Configured) res[masc.core.query.Answer[*Footprint], std.allocator.Error]
```

the footprint of an instruction of row `r` of `file` holding `values` under the context `ctx`, its operands' groups as
the configuration `cfg` forms them, filled into `fp`, which is over the same file

| Parameter | |
| :--- | :--- |
| **returns** | `fp` when every part of it is decided, else why not, `fp` then holding nothing of it. refused only when the allocator cannot hold its writes |

### kills

```mach
pub fun kills(fp: *Footprint, other: masc.core.register.Id) bool
```

whether the instruction `fp` is the footprint of leaves no bit of register `other` holding its old value, as `kills_of`
decides from its parts

### kills_of

```mach
pub fun kills_of(file: *masc.core.register.File, clobbers: *u64, flags: masc.core.effect.Flags, writes: *masc.core.effect.Written, count: usize, other: masc.core.register.Id) bool
```

whether an instruction leaves no bit of register `other` of `file` holding its old value, from the parts of its
footprint: the words of its clobbers, its flags and its `count` writes at `writes`. a write overwrites it, as
register.overwrites decides from the written register's row and what its write leaves, or it is a flag the
instruction leaves defined, which no operand value leaves as it was, or unspecified, each flag a row written whole. a
register the file has no row of is never killed

### covers

```mach
pub fun covers(r: *masc.core.row.Row, op: u8, ctx: *masc.core.state.Context, cfg: masc.core.config.Configured) masc.core.query.Answer[u32]
```

how many registers one value of operand `op` of row `r` covers under configuration `cfg` and the context `ctx`

| Parameter | |
| :--- | :--- |
| **returns** | the count, or why it is not decided: the operand's groups turn on configuration state `cfg` does not hold |

