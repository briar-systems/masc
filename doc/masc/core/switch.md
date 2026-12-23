[masc](../README.md) / [core](README.md) / **switch**

# masc.core.switch

how code switches a state value itself, as data of each set

a row's timing may depend on no input only under a state value
(`masc.core.ct`), as aarch64's dit=on, or an operand's role may hold only
under one (`masc.core.operand.Held`), as aarch64's nep=on, and a compiler
that needs a value around the code it emits switches it there. it reads the
state into a register it keeps, sets the value, and on every exit restores the state from
that register, so code entered under the value leaves it so and code entered
outside it leaves it as it found it. each of the three is a sequence of rows,
each operand of which takes a fixed value, the register the read saved the
state into, or a scratch register the caller chooses for that sequence
alone, so a switch of more than one instruction or one that needs a register
of its own is a table of the same shape. a set states a switch only for a
value code switches at the privilege a program runs at: aarch64's PSTATE.DIT
is read and written with mrs and msr at el0, and so is FPCR.NEP, which a
constant-time function clears where an instruction's use of an operand
depends on it and the target's system does not establish it. x86's doitm is set through an
msr only the kernel writes, risc-v's zkt is an extension the processor
implements and no state, and wasm and spir-v have no state, so they state
none.

Source: [`src/core/switch.mach`](../../../src/core/switch.mach)

Uses types from [`masc.core.dispatch`](dispatch.md), [`masc.core.operand`](operand.md), [`masc.core.register`](register.md), [`masc.core.requirement`](requirement.md), [`masc.core.row`](row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Source`](#source) | `tag` | where one operand of a step takes its value from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count |
| [`Step`](#step) | `rec` | one instruction of a switch |
| [`Steps`](#steps) | `rec` | a sequence of steps as a pointer to static steps and a count, in the order they run |
| [`Scratch`](#scratch) | `rec` | the class of each scratch register a switch's sequences name, by its index in the set's register file, in the order of the scratch index |
| [`Switch`](#switch) | `rec` | how code switches one state value itself |
| [`Switches`](#switches) | `rec` | switches as a pointer to static switches and a count, at most one per state value |
| [`Instruction`](#instruction) | `rec` | one instruction of a switch as placed |

| Functions | |
| :--- | :--- |
| [`switching`](#switching) | the switch of state value `state`, the atom a constant-time condition names, none for an extension or a value code cannot switch itself |
| [`instruction`](#instruction-1) | step `s` of switch `sw` placed into `out`, its saved register `saved` and its scratch registers `scratch` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SOURCES` | `Sources` | `Sources{...}` |  |
| `NO_STEPS` | `Steps` | `Steps{...}` |  |
| `NO_SCRATCH` | `Scratch` | `Scratch{...}` |  |
| `NO_SWITCHES` | `Switches` | `Switches{...}` | the switches of a set whose code switches no state value itself |

## Types

### Source

```mach
pub tag Source: u8 {
    value: masc.core.operand.Value;
    saved;
    scratch: u8;
}
```

where one operand of a step takes its value from

| Case | Payload | |
| :--- | :--- | :--- |
| `value` | `masc.core.operand.Value` | this value, the same wherever the switch is placed, as the system register dit or the immediate 1 |
| `saved` |  | the register the read saves the state into, which the restore reads back |
| `scratch` | `u8` | the scratch register of this index the caller chooses, live within the one sequence of the step |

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

one instruction of a switch

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row it encodes, by its index in the set's rows |
| `values` | `Sources` | where each operand of the row takes its value from, one per operand |

### Steps

```mach
pub rec Steps {
    at:  *Step;
    len: u32;
}
```

a sequence of steps as a pointer to static steps and a count, in the order they run

### Scratch

```mach
pub rec Scratch {
    at:  *u16;
    len: u32;
}
```

the class of each scratch register a switch's sequences name, by its index in the set's register file, in the order
of the scratch index

### Switch

```mach
pub rec Switch {
    state:   masc.core.requirement.Id;
    saved:   u16;
    mask:    u64;
    held:    u64;
    scratch: Scratch;
    read:    Steps;
    set:     Steps;
    restore: Steps;
}
```

how code switches one state value itself

| Field | Type | |
| :--- | :--- | :--- |
| `state` | `masc.core.requirement.Id` | the atom of the state value, as aarch64's dit=on, the one a constant-time condition names |
| `saved` | `u16` | the class of the register the read saves the state into, by its index in the set's register file |
| `mask` | `u64` | the bits of the saved register that hold the state |
| `held` | `u64` | those bits while the state is at the value, so a caller that tests whether the state was already at it before setting it reads `saved & mask == held` |
| `scratch` | `Scratch` | the class of each scratch register its sequences name, NO_SCRATCH for none |
| `read` | `Steps` | the sequence that saves the state into the saved register |
| `set` | `Steps` | the sequence that sets the state to the value |
| `restore` | `Steps` | the sequence that sets the state back from the saved register |

### Switches

```mach
pub rec Switches {
    at:  *Switch;
    len: u32;
}
```

switches as a pointer to static switches and a count, at most one per state value

### Instruction

```mach
pub rec Instruction {
    row:    *masc.core.row.Row;
    values: [operand.MAX_OPERANDS]masc.core.operand.Value;
}
```

one instruction of a switch as placed

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row it encodes |
| `values` | `[operand.MAX_OPERANDS]masc.core.operand.Value` | its operand values, one per operand of the row |

## Functions

### switching

```mach
pub fun switching(all: Switches, state: masc.core.requirement.Id) opt[*Switch]
```

the switch of state value `state`, the atom a constant-time condition names, none for an extension or a value code
cannot switch itself

### instruction

```mach
pub fun instruction(codec: *masc.core.dispatch.Codec, sw: *Switch, s: *Step, saved: masc.core.register.Id, scratch: *masc.core.register.Id, out: *Instruction) bool
```

step `s` of switch `sw` placed into `out`, its saved register `saved` and its scratch registers `scratch`

| Parameter | |
| :--- | :--- |
| `codec` | the set's codec, whose rows the step indexes |
| `scratch` | one register per class of the switch's scratch, in order, nil for a switch with none |
| **returns** | whether every operand took a value, false for a row past the codec's, a register of another class than the switch names, or sources that are not one per operand of the row |

