[masc](../README.md) / [core](README.md) / **set**

# masc.core.set

the registration record of an instruction set, and the registry shape

a set is one static record: the architectures it serves, named by mink's
catalog, each with the state its code enters and the frame state its
functions start in, its execution state axes, its codec, its extension
catalog, the binding of its fixup kinds to mink's relocation kinds, its
relaxation rows, the inverse of each conditional branch, its compressions,
its code fill, its alignment marker, its data fixups, the fixups that cover
a sequence or carry a marker, how its immediates fold a pc-relative symbol,
its assembly syntax, its source dialect, its configuration state, whether
it classifies its rows' timing and how its code switches a state value
itself. the registry of every set is masc.isa's.
what a set does not have is absent, never a stand-in: spir-v has no
register file, no fixups, no relaxations, no inverses and no fill.

Source: [`src/core/set.mach`](../../../src/core/set.mach)

Uses types from [`masc.core.compress`](compress.md), [`masc.core.config`](config.md), [`masc.core.ct`](ct.md), [`masc.core.dispatch`](dispatch.md), [`masc.core.extension`](extension.md), [`masc.core.fill`](fill.md), [`masc.core.fixup`](fixup.md), [`masc.core.invert`](invert.md), [`masc.core.mode`](mode.md), [`masc.core.operand`](operand.md), [`masc.core.register`](register.md), [`masc.core.relax`](relax.md), [`masc.core.requirement`](requirement.md), [`masc.core.source`](source.md), [`masc.core.state`](state.md), [`masc.core.stating`](stating.md), [`masc.core.switch`](switch.md), [`masc.core.syntax`](syntax.md), [`masc.core.trait`](trait.md).

| Type | | |
| :--- | :--- | :--- |
| [`Rules`](#rules) | `rec` | rules of mink's call frame model as a pointer to static rules and a count |
| [`Frame`](#frame) | `rec` | the call frame state every function of an architecture starts in, as a dwarf cie states it, which the builder states on each frame record it makes (`build.cfi_start`) |
| [`Names`](#names) | `rec` | names as a pointer to static strings and a count |
| [`Gate`](#gate) | `rec` | one way into a supervisor or a monitor: a system call, a software interrupt or a hypercall, whose handler reads the registers its convention names whatever the instruction's operands say |
| [`Gates`](#gates) | `rec` | gates as a pointer to static gates and a count |
| [`Arch`](#arch) | `rec` | one architecture a set serves, the state its code enters and the frame state its functions start in |
| [`Convention`](#convention) | `rec` | what code assembled under one abi row asks of the selection and state it is assembled under |
| [`Conventions`](#conventions) | `rec` | conventions as a pointer to rows and a count |
| [`Arches`](#arches) | `rec` | architectures as a pointer to rows and a count |
| [`Parcel`](#parcel) | `def` | how many bytes the code at `at` of the `len` bytes at `data` takes by the set's length encoding under the context the code is decoded in, at least one and at most the bytes left, as risc-v reads it from the low bits of the first parcel and the extensions held, x86 takes one byte and aarch64 four, so undecodable code is printed in the units the hardware steps over and decoding resumes where it would |
| [`Set`](#set) | `rec` | the registration record of one instruction set |

| Functions | |
| :--- | :--- |
| [`arch_of`](#arch_of) | the row of `s` for architecture `arch`, none when the set does not serve it |
| [`context_make`](#context_make) | the context of `selection` for architecture row `arch` of `s`, at the architecture's initial state and then what the selection's spelling states, with its view of the set's register file made into `view`, which the caller keeps for as long as the context |
| [`unconventional`](#unconventional) | the convention of `s` for abi row `abi` that `ctx` is not admitted by, none when every one admits it |
| [`owner_of`](#owner_of) | the row of `s` that derives `x`, none when the set derives nothing on it |
| [`gates_timing`](#gates_timing) | whether `id` appears in the condition of any row's constant-time gate in `s`, whether as an atom the condition needs or one it excludes, for extensions and state values alike |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_RULES` | `Rules` | `Rules{...}` | the empty list of rules |
| `NO_CONVENTIONS` | `Conventions` | `Conventions{...}` | the conventions of a set whose abi rows ask nothing of a selection |

## Types

### Rules

```mach
pub rec Rules {
    at:  *mink.model.frame.Rule;
    len: u32;
}
```

rules of mink's call frame model as a pointer to static rules and a count

### Frame

```mach
pub rec Frame {
    cfa_register:    masc.core.register.Id;
    cfa_offset:      i64;
    return_saved_at: opt[i64];
    code_align:      u64;
    data_align:      i64;
    initial:         Rules;
}
```

the call frame state every function of an architecture starts in, as a dwarf cie states it, which the builder states
on each frame record it makes (`build.cfi_start`). the return address column is mink's (`Arch.unwind.ra`), never the
set's

| Field | Type | |
| :--- | :--- | :--- |
| `cfa_register` | `masc.core.register.Id` | the register the canonical frame address is an offset from at entry, the stack pointer |
| `cfa_offset` | `i64` | that offset, as x86_64's 8 past rsp, where the call pushed the return address, and risc-v's 0 |
| `return_saved_at` | `opt[i64]` | where the return address lies at entry, from the canonical frame address, as x86_64's -8, none where it is in a register, the return address column's, as risc-v's ra and aarch64's x30 |
| `code_align` | `u64` | the factor code offsets are stated in |
| `data_align` | `i64` | the factor data offsets are stated in, in the architecture's cie, negative for a stack that grows down, as x86_64's -8 and riscv64's and aarch64's -4 |
| `initial` | `Rules` | the rules in effect at entry beyond the canonical frame address and the return address, in dwarf numbers, none for every member so far |

### Names

```mach
pub rec Names {
    at:  *str;
    len: u32;
}
```

names as a pointer to static strings and a count

### Gate

```mach
pub rec Gate {
    mnemonics: Names;
    reads:     Names;
}
```

one way into a supervisor or a monitor: a system call, a software interrupt or a hypercall, whose handler reads the
registers its convention names whatever the instruction's operands say

| Field | Type | |
| :--- | :--- | :--- |
| `mnemonics` | `Names` | the instructions that enter it |
| `reads` | `Names` | the registers the handler reads, by name: its call number and arguments |

### Gates

```mach
pub rec Gates {
    at:  *Gate;
    len: u32;
}
```

gates as a pointer to static gates and a count

### Arch

```mach
pub rec Arch {
    arch:    *mink.catalog.arch.Arch;
    enters:  masc.core.requirement.Requirement;
    initial: masc.core.state.Settings;
    frame:   *Frame;
    gates:   Gates;
}
```

one architecture a set serves, the state its code enters and the frame state its functions start in

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | the row of mink's architecture catalog |
| `enters` | `masc.core.requirement.Requirement` | what a context must hold to build for it, over extensions and state values, as riscv32 needs xlen=32 and the i base, which a selection of another width or base does not meet |
| `initial` | `masc.core.state.Settings` | the value each of the set's axes starts at, over which a selection's spelling states its own, as x86_64 starts at width=64 and i386 at width=32 |
| `frame` | `*Frame` | the call frame state its functions start in, nil exactly where mink states no unwind facts for it, as spir-v and wasm, whose code has no call frames |
| `gates` | `Gates` | the ways its code enters a supervisor or a monitor, none for an architecture with none |

### Convention

```mach
pub rec Convention {
    abi:     *mink.catalog.arch.Abi;
    admits:  masc.core.requirement.Requirement;
    refusal: str;
}
```

what code assembled under one abi row asks of the selection and state it is assembled under

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | the row of mink's architecture catalog |
| `admits` | `masc.core.requirement.Requirement` | the contexts an object may be built under the row with, over extensions and state values, as ilp32e admits none holding d |
| `refusal` | `str` | why an object under the row whose context it does not admit is refused, with where that is stated |

### Conventions

```mach
pub rec Conventions {
    at:  *Convention;
    len: u32;
}
```

conventions as a pointer to rows and a count

### Arches

```mach
pub rec Arches {
    at:  *Arch;
    len: u32;
}
```

architectures as a pointer to rows and a count

### Parcel

```mach
pub def Parcel: fun(*masc.core.state.Context, *u8, usize, usize) usize
```

how many bytes the code at `at` of the `len` bytes at `data` takes by the set's length encoding under the context the
code is decoded in, at least one and at most the bytes left, as risc-v reads it from the low bits of the first parcel
and the extensions held, x86 takes one byte and aarch64 four, so undecodable code is printed in the units the hardware
steps over and decoding resumes where it would

### Set

```mach
pub rec Set {
    arches:      Arches;
    states:      masc.core.state.Axes;
    codec:       *masc.core.dispatch.Codec;
    extensions:  *masc.core.extension.Catalog;
    bindings:    masc.core.fixup.Bindings;
    locals:      masc.core.fixup.Locals;
    relax:       masc.core.relax.Relaxations;
    invert:      masc.core.invert.Inversions;
    compress:    masc.core.compress.Compressions;
    fill:        *masc.core.fill.Fill;
    realign:     masc.core.operand.FixupKind;
    data:        masc.core.fixup.Data;
    spans:       masc.core.fixup.Spans;
    syntax:      *masc.core.syntax.Syntax;
    traits:      masc.core.trait.Owners;
    statings:    masc.core.stating.Statings;
    conventions: Conventions;
    assembly:    masc.core.mode.Modes;
    pairs:       masc.core.fixup.Pairs;
    source:      masc.core.source.Source;
    parcel:      Parcel;
    config:      *masc.core.config.Hooks;
    ct:          masc.core.ct.Timing;
    switches:    masc.core.switch.Switches;
    folds:       masc.core.fixup.Folds;
    parts:       masc.core.fixup.Parts;
}
```

the registration record of one instruction set

| Field | Type | |
| :--- | :--- | :--- |
| `arches` | `Arches` | the architectures it serves, as riscv64 and riscv32 share one set, each with the state its code enters |
| `states` | `masc.core.state.Axes` | its execution state axes, whose values number on from its catalog's extensions as atoms |
| `codec` | `*masc.core.dispatch.Codec` | its field table, register file, rows and decode dispatch |
| `extensions` | `*masc.core.extension.Catalog` | its extension catalog, levels and selection syntax |
| `bindings` | `masc.core.fixup.Bindings` | its fixup kinds bound to mink's relocation kinds |
| `locals` | `masc.core.fixup.Locals` | its fixup kinds no format relocates, which the builder writes only as a distance it knows, fixup.NO_LOCALS for a set with none |
| `relax` | `masc.core.relax.Relaxations` | its relaxation rows |
| `invert` | `masc.core.invert.Inversions` | the inverse of each of its conditional branch rows, invert.NO_INVERSIONS for a set with none |
| `compress` | `masc.core.compress.Compressions` | its compressions, which the builder applies to every instruction the selection admits a shorter form of |
| `fill` | `*masc.core.fill.Fill` | its code fill, nil for a set that never pads code, as spir-v and wasm |
| `realign` | `masc.core.operand.FixupKind` | the marker fixup kind of code alignment the linker may shrink, after an instruction it may resize, operand.NO_FIXUP for a set whose linker never resizes code |
| `data` | `masc.core.fixup.Data` | the fixup kind of each datum basis and width it relocates |
| `spans` | `masc.core.fixup.Spans` | its fixup kinds whose relocation covers instructions after the one it rides on or carries a marker, as risc-v's relax policy |
| `syntax` | `*masc.core.syntax.Syntax` | its assembly syntax |
| `traits` | `masc.core.trait.Owners` | how it derives each trait axis of its architectures of a class it derives (`trait.Owner`), one row per axis. every such axis a format requires has a row, and one a format may leave unstated has one only where the set states it. a convention axis is the caller's abi row's and a fixed one the architecture row's |
| `statings` | `masc.core.stating.Statings` | the operands of its rows the builder reads as what they state of the object, never as code, as spir-v's OpCapability states a fact and OpMemoryModel two traits. a source axis a row states is owned by it |
| `conventions` | `Conventions` | what each abi row it states one for asks of the context an object is built under, as ilp32e refuses d |
| `assembly` | `masc.core.mode.Modes` | the modes it reads its source under, as risc-v's pic, which are no fact of the object |
| `pairs` | `masc.core.fixup.Pairs` | the fixup kinds of a difference of labels across code the linker may resize, per width |
| `source` | `masc.core.source.Source` | its assembly source dialect |
| `parcel` | `Parcel` | how many bytes the code at an offset takes by the set's length encoding under a context, which a disassembler prints as data when no row decodes it. nil for a set that states none, whose code is not disassembled |
| `config` | `*masc.core.config.Hooks` | its configuration state, which instructions set at run time and its operands' groups read, as risc-v's vtype, nil for a set with none |
| `ct` | `masc.core.ct.Timing` | whether it classifies its rows' timing, cannot guarantee it, as wasm, or classifies none, as spir-v, the one source of constant-time facts for its family |
| `switches` | `masc.core.switch.Switches` | how its code switches a state value itself, as a constant-time function switches aarch64's dit on around its code, switch.NO_SWITCHES for a set whose code switches none |
| `folds` | `masc.core.fixup.Folds` | how its immediates fold a symbol of a pc-relative fixup kind into a number when the distance is known, as risc-v's pcrel_hi20 and pcrel_lo12 to a local label, fixup.NO_FOLDS for a set whose immediates never do |
| `parts` | `masc.core.fixup.Parts` | the part of a symbol's address each fixup kind that forms one holds, which the constant-time walk places addresses by, fixup.NO_PARTS for a set whose code forms none |

## Functions

### arch_of

```mach
pub fun arch_of(s: *Set, arch: *mink.catalog.arch.Arch) opt[*Arch]
```

the row of `s` for architecture `arch`, none when the set does not serve it

### context_make

```mach
pub fun context_make(a: *std.allocator.Allocator, s: *Set, arch: *Arch, selection: *masc.core.extension.Selection, view: *masc.core.register.Available) res[masc.core.state.Context, masc.core.state.Error]
```

the context of `selection` for architecture row `arch` of `s`, at the architecture's initial state and then what the
selection's spelling states, with its view of the set's register file made into `view`, which the caller keeps for as
long as the context. whether it meets `arch.enters` is the builder's to ask

### unconventional

```mach
pub fun unconventional(s: *Set, abi: *mink.catalog.arch.Abi, ctx: *masc.core.state.Context) opt[*Convention]
```

the convention of `s` for abi row `abi` that `ctx` is not admitted by, none when every one admits it

### owner_of

```mach
pub fun owner_of(s: *Set, x: *mink.catalog.trait.Axis) opt[*masc.core.trait.Owned]
```

the row of `s` that derives `x`, none when the set derives nothing on it

### gates_timing

```mach
pub fun gates_timing(s: *Set, id: masc.core.requirement.Id) bool
```

whether `id` appears in the condition of any row's constant-time gate in `s`, whether as an atom the condition needs
or one it excludes, for extensions and state values alike. it reads the rows' classes, so a gated atom a set states
needs nothing else. it answers whether the atom gates timing and not whether it gates only that, as an atom that
gates timing may also add rows, which `requires` states. a set whose timing is not `rows` gates nothing

