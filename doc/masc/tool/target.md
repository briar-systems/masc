[masc](../README.md) / [tool](README.md) / **target**

# masc.tool.target

a target resolved from its spellings

mink's catalog resolves the target a caller names, its system, environment,
architecture, abi and instruction set, every default applied there, and
masc's `masc.isa.check` finds the set serving the architecture and closes
the selection of its instruction set and extensions once. what is left is
the set's mode rows reading each mode flag and the context the selection opens. nothing here reads a spelling or
selects again, so a set whose selection is an ISA string, a level or a
feature list needs nothing of this module.

Source: [`src/tool/target.mach`](../../../src/tool/target.mach)

Uses types from [`masc.asm.model`](../asm/model.md), [`masc.core.extension`](../core/extension.md), [`masc.core.mode`](../core/mode.md), [`masc.core.register`](../core/register.md), [`masc.core.set`](../core/set.md), [`masc.core.state`](../core/state.md), [`masc.format.dialect`](../format/dialect.md), [`masc.isa`](../isa.md).

| Type | | |
| :--- | :--- | :--- |
| [`Switched`](#switched) | `rec` | a mode's switch as a caller gives it: its flag, as `pic`, and whether it is turned on |
| [`Flags`](#flags) | `rec` | switches a caller gives, as a pointer to rows and a count |
| [`Request`](#request) | `rec` | what a caller names beside the target's checked instruction set |
| [`Target`](#target) | `rec` | a resolved target |

| Functions | |
| :--- | :--- |
| [`init`](#init) | `request` opened into `out` over `checked`, the set and closed selection `masc.isa.check` gave, which `out` takes and the caller releases with it |
| [`assembler`](#assembler) | the assembler options of `t`, reading the assembly dialect `d`, its format facts from `formats`, with the directive layers `layers` over the assembler's own, for the object named `name` |
| [`dnit`](#dnit) | give back what `t` owns |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_FLAGS` | `Flags` | `Flags{...}` | the mode flags of a caller that states none |
| `MODE` | `str` | `"mode"` | the parts of a request a refusal names: a mode flag, and the selection the instruction set spells |
| `SELECTION` | `str` | `"selection"` |  |

## Types

### Switched

```mach
pub rec Switched {
    flag: str;
    on:   bool;
}
```

a mode's switch as a caller gives it: its flag, as `pic`, and whether it is turned on

### Flags

```mach
pub rec Flags {
    at:  *Switched;
    len: u32;
}
```

switches a caller gives, as a pointer to rows and a count

### Request

```mach
pub rec Request {
    abi:   *mink.catalog.arch.Abi;
    isa:   str;
    modes: Flags;
}
```

what a caller names beside the target's checked instruction set

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | the abi row as mink's catalog resolved it, nil where the architecture's family names none |
| `isa` | `str` | the instruction set as mink's catalog spells it, which a refusal of the selection names, empty for none |
| `modes` | `Flags` | the switches that start the set's assembler modes at a value, each mode at most once |

### Target

```mach
pub rec Target {
    arch:      *mink.catalog.arch.Arch;
    set:       *masc.core.set.Set;
    selection: masc.core.extension.Selection;
    available: masc.core.register.Available;
    context:   masc.core.state.Context;
    abi:       *mink.catalog.arch.Abi;
    modes:     [mode.MAX_MODES]masc.core.mode.Setting;
    moded:     u32;
}
```

a resolved target. it holds the selection and the view its context points at, so it lives where `init` made it

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | the architecture |
| `set` | `*masc.core.set.Set` | the set serving it |
| `selection` | `masc.core.extension.Selection` | the closed selection |
| `available` | `masc.core.register.Available` | the register file viewed through the context |
| `context` | `masc.core.state.Context` | the object's context: the selection at the state the architecture starts it at |
| `abi` | `*mink.catalog.arch.Abi` | the abi row, nil where the architecture's family names none |
| `modes` | `[mode.MAX_MODES]masc.core.mode.Setting` | the assembler modes the flags start at a value, the first `moded` of them |
| `moded` | `u32` | how many modes the flags set |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, checked: *masc.isa.Checked, request: Request, out: *Target) err[mink.base.fail.Fail]
```

`request` opened into `out` over `checked`, the set and closed selection `masc.isa.check` gave, which `out` takes
and the caller releases with it. a refusal leaves `checked` with the caller and nothing in `out` to release

### assembler

```mach
pub fun assembler(t: *Target, formats: *mink.format.registry.Registry, d: *masc.format.dialect.Dialect, layers: masc.asm.model.Layers, name: str) masc.asm.model.Options
```

the assembler options of `t`, reading the assembly dialect `d`, its format facts from `formats`, with the directive
layers `layers` over the assembler's own, for the object named `name`

### dnit

```mach
pub fun dnit(t: *Target)
```

give back what `t` owns

