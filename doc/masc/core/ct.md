[masc](../README.md) / [core](README.md) / **ct**

# masc.core.ct

the constant-time class every row references, the set's timing, and the one refusal

a row's class says which of its inputs its timing depends on. a row is
dependent, independent, or independent under a condition: a requirement
over the atoms of its set, extensions as risc-v's zkt and zvkt or state
values as aarch64's dit=on or x86's doitm=on, held through the context like
any requirement, but for the inputs it states remain, as zvkt leaves the
mask and vector configuration. an input is an operand position, the data
of the implicit accesses, or a register no operand names. masc states the
condition only, and whether a program turns it on is decided by the linker
from the code that survives, or for a state value code switches itself, as
dit=on, by the compiler around the code that needs it, with the rows the set
states for it (`masc.core.switch`). the class covers timing alone. addresses,
access lengths and branch conditions and targets always matter, and the
walk reads those from the effect, never from the class. masc's rows are the one source of these facts for every
family: a set classifies its rows' timing, states that its timing is not
guaranteed, as wasm, whose code a later compiler schedules, so constant-time
code of it is walked as any other's but for its rows' latency and compiles
with a warning, or states that it classifies none, as spir-v, so
constant-time code of it is refused. every caller that refuses a
secret, or a constant-time requirement a set cannot meet, reports the one
refusal record here, worded once, and every caller that warns of a timing
not guaranteed words it once, here.

Source: [`src/core/ct.mach`](../../../src/core/ct.mach)

Uses types from [`masc.core.effect`](effect.md), [`masc.core.operand`](operand.md), [`masc.core.register`](register.md), [`masc.core.requirement`](requirement.md), [`masc.core.state`](state.md), [`masc.core.unmet`](unmet.md).

| Type | | |
| :--- | :--- | :--- |
| [`Registers`](#registers) | `tag` | the registers no operand names whose values an instruction's timing depends on |
| [`Inputs`](#inputs) | `rec` | the inputs an instruction's timing depends on |
| [`Gate`](#gate) | `rec` | independence under a condition, but for the inputs that remain |
| [`Class`](#class) | `tag` | a row's constant-time class |
| [`Timing`](#timing) | `tag` | whether a set classifies its rows' timing |
| [`Input`](#input) | `tag` | where a secret reaching an instruction is |
| [`Reason`](#reason) | `def` | what a secret reached, or why no code of the set can run in constant time |
| [`Refusal`](#refusal) | `rec` | a constant-time refusal, the one record the walk, the inline assembly scan and mirl report |
| [`Required`](#required) | `tag` | how a constant-time requirement on code of a set is answered |

| Functions | |
| :--- | :--- |
| [`classified`](#classified) | whether a set of timing `t` classifies its rows, so each row's class is its own to state |
| [`inputs`](#inputs-1) | the inputs a row of class `c` depends on under the context `ctx` |
| [`is_empty`](#is_empty) | whether `in` names no input |
| [`holds`](#holds) | whether the input `at` is one `in` names, its registers rows of `file` |
| [`independent`](#independent) | whether a row of class `c` depends on no input under the context `ctx` |
| [`refusal`](#refusal-1) | the refusal of a secret reaching `reason` through operand `op` |
| [`refusal_of`](#refusal_of) | the refusal of a secret reaching `reason` through operand `op` in `bytes` of a value `width` bytes wide |
| [`latency`](#latency) | the refusal of a secret at `at`, an input a row of class `c` reads, under the context `ctx`, none when its timing does not depend on it there, the one decision the walk and mirl take |
| [`required`](#required-1) | how a constant-time requirement on code of a set whose timing is `t` is answered |
| [`message`](#message) | the one wording of `r`'s reason |
| [`spell`](#spell) | `r` spelled onto `out`: its wording, and what of the condition the context lacked as the one renderer of an unmet requirement words it, when anything would have made the row independent |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ALL_INPUTS` | `Inputs` | `Inputs{...}` | every input: each operand position, the accesses' data and each register no operand names |
| `NO_INPUTS` | `Inputs` | `Inputs{...}` | no input |
| `DEPENDENT` | `Class` | `Class.dependent{...}` | the class of a row no constant-time list names: dependent on every input |
| `INDEPENDENT` | `Class` | `Class.independent{...}` | the class of a row whose timing depends on no input under any selection |
| `LATENCY` | `Reason` | `0` |  |
| `CONTROL` | `Reason` | `1` |  |
| `MEMORY` | `Reason` | `2` |  |
| `UNCLASSIFIED` | `Reason` | `3` |  |
| `UNCHECKED` | `Reason` | `4` |  |
| `STORED` | `Reason` | `5` |  |
| `RESULT` | `Reason` | `6` |  |
| `POINTED` | `Reason` | `7` |  |
| `UNSTATED` | `Reason` | `8` |  |
| `FIXED` | `Reason` | `9` |  |
| `SWITCHED` | `Reason` | `10` |  |
| `UNBOUNDED` | `Reason` | `11` |  |
| `FRAMED` | `Reason` | `12` |  |
| `UNDECLARED` | `Reason` | `13` |  |
| `REASONS` | `u32` | `14` |  |
| `UNGUARANTEED` | `str` | `"constant time required of code whose instruction set cannot guarantee any instruction's timing, as a later compiler schedules it"` | the warning of a constant-time requirement on code of a set whose timing is not guaranteed, its one wording |

## Types

### Registers

```mach
pub tag Registers: u8 {
    every;
    only: masc.core.effect.Set;
}
```

the registers no operand names whose values an instruction's timing depends on

| Case | Payload | |
| :--- | :--- | :--- |
| `every` |  | each such register it reads, whatever the set's register file holds |
| `only` | `masc.core.effect.Set` | these rows of the set's register file, as the vector mask v0 and the vl and vtype a zvkt row keeps |

### Inputs

```mach
pub rec Inputs {
    operands: masc.core.operand.Positions;
    accesses: bool;
    implicit: Registers;
}
```

the inputs an instruction's timing depends on. a position the row only
writes holds no value before it, so only the positions it reads count

a row of a typed stream takes its values from the operand stack, which no field here names, so the walk answers code
of a typed stream whose set classifies its rows `walk.TIMED`, and asks no latency of a set that does not. no set masc
has is both, so nothing here names a popped value. a set that is would name one by its depth from the top of what the
instruction pops, as `effect.Control` and `effect.Access` name theirs, so the name would hold whichever type of the
signature the value belongs to and however many values that type stands for under the stream. adding it would mean:
  - a `popped: operand.Positions` member of `Inputs`, bit n the value at depth n and the last bit every value past it,
    as a call's params are, `operand.ALL_POSITIONS` in `ALL_INPUTS` and `operand.NO_POSITIONS` in `NO_INPUTS`, so the
    class of a row no list names would hold as it stands
  - a `popped: u8` case of `Input`, the depth, which `holds` would test against the mask, the last bit standing for all
    past it
  - `is_empty` and `within` treating the mask as they treat `operands`
  - no input for an entry an operand names, as wasm local.get's: the value read from it is that operand's position, as
    the value a register operand holds is
  - the walk's `latency` asking `Input.popped` for each secret value of the instruction's pops beside what it asks now,
    its state holding each value by depth already, and `check_timed` dropping the TIMED answer
nothing else would move: `Gate` holds two `Inputs`, and the set's rows would state the mask in their cited lists

| Field | Type | |
| :--- | :--- | :--- |
| `operands` | `masc.core.operand.Positions` | the operand positions whose values matter |
| `accesses` | `bool` | whether the data its implicit accesses read matters, as x86 repe cmps stops at the first difference |
| `implicit` | `Registers` | the registers no operand names whose values matter |

### Gate

```mach
pub rec Gate {
    condition: masc.core.requirement.Requirement;
    inputs:    Inputs;
    remaining: Inputs;
}
```

independence under a condition, but for the inputs that remain

| Field | Type | |
| :--- | :--- | :--- |
| `condition` | `masc.core.requirement.Requirement` | the requirement under which the timing depends on no input but the remaining, over extensions and state values, never empty |
| `inputs` | `Inputs` | the inputs it depends on when the context does not meet the condition |
| `remaining` | `Inputs` | the inputs it still depends on when the context meets it, each one of inputs, NO_INPUTS for none, as zvkt leaves v0, vl and vtype to every row it lists and vs1 or rs1 to vrgather and vslide |

### Class

```mach
pub tag Class: u8 {
    dependent: Inputs;
    independent;
    conditional: Gate;
}
```

a row's constant-time class

| Case | Payload | |
| :--- | :--- | :--- |
| `dependent` | `Inputs` | its timing depends on these inputs |
| `independent` |  | its timing depends on no input |
| `conditional` | `Gate` | its timing depends on the gate's remaining inputs only when the context holds its condition |

### Timing

```mach
pub tag Timing: u8 {
    rows;
    unguaranteed;
    none;
}
```

whether a set classifies its rows' timing

| Case | Payload | |
| :--- | :--- | :--- |
| `rows` |  | each row's class states it, every row no cited list names dependent |
| `unguaranteed` |  | no instruction's timing is classified and none can be, as wasm, whose code a later compiler schedules, so the walk refuses a secret reaching a control transfer or an address as elsewhere, asks no row's latency, and a constant-time requirement it meets is met with a warning, worded UNGUARANTEED |
| `none` |  | no instruction's timing is classified, as spir-v, so a constant-time requirement on code of the set is refused, worded UNCLASSIFIED |

### Input

```mach
pub tag Input: u8 {
    operand:  u8;
    register: masc.core.register.Id;
    access;
}
```

where a secret reaching an instruction is

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the value of the operand at this position |
| `register` | `masc.core.register.Id` | a register no operand names, which the instruction reads |
| `access` |  | the data an implicit access reads |

### Reason

```mach
pub def Reason: u8
```

what a secret reached, or why no code of the set can run in constant time

| Field | Type | |
| :--- | :--- | :--- |
| `LATENCY` |  | an input the instruction's timing depends on |
| `CONTROL` |  | the condition or the target of a control transfer |
| `MEMORY` |  | the address or the length of a memory access |
| `UNCLASSIFIED` |  | a constant-time requirement on code of a set whose timing is `none` |
| `UNCHECKED` |  | a secret reaching a callee through what its caller's model does not state it is checked constant time in |
| `STORED` |  | a secret stored through a memory access its producer states holds no secret |
| `RESULT` |  | a secret left at a return in a result its function's declaration states public |
| `POINTED` |  | a secret in memory a pointer the callee's declaration states reaches public storage points into |
| `UNSTATED` |  | a secret stored through a memory access nothing states the secrecy of, off no frame slot and no global a seed states secret |
| `FIXED` |  | a secret left in a register every function holds public at its entry, or where code of a typed stream returns, in an entry a callee reaches, as a wasm global |
| `SWITCHED` |  | a state the walk proves the code under written by an instruction its producer does not state is its own switch, as the timing mode or aarch64's fpcr.nep |
| `UNBOUNDED` |  | a secret copied or filled over a length known only when the code runs, which constant-time code moves only over a length known when it is compiled |
| `FRAMED` |  | a store of code the producer did not make, an inline block's, onto a slot the frame code saves a register in |
| `UNDECLARED` |  | a secret reaching a callee checked constant time through what its declaration states public, as a public parameter's register or stack bytes |

### Refusal

```mach
pub rec Refusal {
    reason:  Reason;
    operand: u8;
    unmet:   masc.core.unmet.Unmet;
    bytes:   u64;
    width:   u8;
}
```

a constant-time refusal, the one record the walk, the inline assembly scan
and mirl report. its location is the caller's

| Field | Type | |
| :--- | :--- | :--- |
| `reason` | `Reason` | what the secret reached |
| `operand` | `u8` | the operand holding the secret, NO_OPERAND when a register, flag or access no operand names holds it |
| `unmet` | `masc.core.unmet.Unmet` | what of the condition under which a latency refusal's row would not depend on the refused input the context it was refused under lacks, nothing when no condition would |
| `bytes` | `u64` | the bytes of the value a store, a result piece or an argument holds that may hold the secret, bit k its k-th from the least significant, where the walk holds that value byte by byte |
| `width` | `u8` | the bytes of that value, 0 where the walk holds it whole |

### Required

```mach
pub tag Required: u8 {
    held;
    unguaranteed;
    refused: Refusal;
}
```

how a constant-time requirement on code of a set is answered

| Case | Payload | |
| :--- | :--- | :--- |
| `held` |  | the set classifies its rows, so the walk decides the code |
| `unguaranteed` |  | the set cannot guarantee its timing, so the walk decides the code but for its rows' latency, and code it clears is met with a warning worded UNGUARANTEED |
| `refused` | `Refusal` | the set classifies no timing, so the requirement is refused, worded UNCLASSIFIED |

## Functions

### classified

```mach
pub fun classified(t: Timing) bool
```

whether a set of timing `t` classifies its rows, so each row's class is its own to state

### inputs

```mach
pub fun inputs(c: *Class, ctx: *masc.core.state.Context) Inputs
```

the inputs a row of class `c` depends on under the context `ctx`

### is_empty

```mach
pub fun is_empty(in: *Inputs) bool
```

whether `in` names no input

### holds

```mach
pub fun holds(in: *Inputs, file: *masc.core.register.File, at: Input) bool
```

whether the input `at` is one `in` names, its registers rows of `file`

### independent

```mach
pub fun independent(c: *Class, ctx: *masc.core.state.Context) bool
```

whether a row of class `c` depends on no input under the context `ctx`

### refusal

```mach
pub fun refusal(reason: Reason, op: u8) Refusal
```

the refusal of a secret reaching `reason` through operand `op`

### refusal_of

```mach
pub fun refusal_of(reason: Reason, op: u8, bytes: u64, width: u8) Refusal
```

the refusal of a secret reaching `reason` through operand `op` in `bytes` of a value `width` bytes wide

### latency

```mach
pub fun latency(c: *Class, ctx: *masc.core.state.Context, file: *masc.core.register.File, at: Input) opt[Refusal]
```

the refusal of a secret at `at`, an input a row of class `c` reads, under the context `ctx`, none when its timing
does not depend on it there, the one decision the walk and mirl take. it names what of the row's condition the
context lacks when meeting it would leave `at` unread by the timing, and nothing when `at` remains

### required

```mach
pub fun required(t: Timing) Required
```

how a constant-time requirement on code of a set whose timing is `t` is answered

### message

```mach
pub fun message(r: *Refusal) str
```

the one wording of `r`'s reason

### spell

```mach
pub fun spell(r: *Refusal, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

`r` spelled onto `out`: its wording, and what of the condition the context lacked as the one renderer of an unmet
requirement words it, when anything would have made the row independent

