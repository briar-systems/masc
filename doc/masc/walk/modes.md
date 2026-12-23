[masc](../README.md) / [walk](README.md) / **modes**

# masc.walk.modes

Source: [`src/walk/modes.mach`](../../../src/walk/modes.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.ct`](../core/ct.md), [`masc.core.footprint`](../core/footprint.md), [`masc.core.operand`](../core/operand.md).

| Functions | |
| :--- | :--- |
| [`index_modes`](#index_modes) | the rows of each register a state value the walk reads under is held in marked in `w.moding`, as the timing mode's state or the float control a scalar float instruction's merge reads, so no instruction of the code changes the context the walk proves it under |
| [`switches_mode`](#switches_mode) | whether `ins` at `at` changes the state the walk reads under where it is none of the code's own switches: it writes a register a state value is held in, as `msr fpcr, x0`, or it is of a row a step of a switch's set takes whose operands are all fixed values and given another immediate than the step gives it there, as `msr dit, #0` where the set is `msr dit, #1` |
| [`unheld_needs`](#unheld_needs) | refusal `r` of a read of operand `o` the operand makes only under a state the context admits, as an aarch64 fabs destination's on a target that does not establish FPCR.NEP clear around code the function does not switch it for, naming the state that would leave it out: no atom of the state's one alternative, as `no nep=on`, which `core_unmet.spell_refusal` words as what establishes the other value |
| [`leaves_fixed`](#leaves_fixed) | whether `ins` leaves a secret in `p` in a row of a register the seeds state no instruction may leave one in, one it writes or clobbers |

---

## Functions

### index_modes

```mach
pub fun index_modes(w: *Walk) err[std.allocator.Error]
```

the rows of each register a state value the walk reads under is held in marked in `w.moding`, as the timing mode's
state or the float control a scalar float instruction's merge reads, so no instruction of the code changes the
context the walk proves it under

### switches_mode

```mach
pub fun switches_mode(w: *Walk, at: usize, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint) bool
```

whether `ins` at `at` changes the state the walk reads under where it is none of the code's own switches: it writes a
register a state value is held in, as `msr fpcr, x0`, or it is of a row a step of a switch's set takes whose operands
are all fixed values and given another immediate than the step gives it there, as `msr dit, #0` where the set is
`msr dit, #1`. a step that reads or writes the saved or a scratch register computes a value, as nep's clear of a bit,
and changes the state only through a write of the register it is held in

### unheld_needs

```mach
pub fun unheld_needs(w: *Walk, o: *masc.core.operand.Operand, r: *masc.core.ct.Refusal)
```

refusal `r` of a read of operand `o` the operand makes only under a state the context admits, as an aarch64 fabs
destination's on a target that does not establish FPCR.NEP clear around code the function does not switch it for,
naming the state that would leave it out: no atom of the state's one alternative, as `no nep=on`, which
`core_unmet.spell_refusal` words as what establishes the other value

### leaves_fixed

```mach
pub fun leaves_fixed(w: *Walk, p: *Point, fp: *masc.core.footprint.Footprint) bool
```

whether `ins` leaves a secret in `p` in a row of a register the seeds state no instruction may leave one in, one it
writes or clobbers

