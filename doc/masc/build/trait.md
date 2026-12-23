[masc](../README.md) / [build](README.md) / **trait**

# masc.build.trait

the traits an object states: what the source and its instructions say, and what the object's format is given at finish

Source: [`src/build/trait.mach`](../../../src/build/trait.mach)

Uses types from [`masc.core.state`](../core/state.md).

| Functions | |
| :--- | :--- |
| [`attribute`](#attribute) | the axis of the object's architecture the attribute `tag` names in its format, none when it names none, as risc-v's `stack_align` or 4 names riscv-stack-align on elf |
| [`setting`](#setting) | the setting the value `v` written for the attribute that encodes `x` states on it in the object's format, as risc-v's `atomic_abi, 1` states a6c |
| [`spells_selection`](#spells_selection) | whether the set states `x` as the object's selection's spelling, so a statement of it names a selection |
| [`state`](#state) | trait `t` stated of the object by its source, as risc-v's `.attribute stack_align, 16`, a later statement on the same axis taking its place |
| [`view`](#view) | the context what is emitted next is written under, which admits and encodes it |
| [`traits`](#traits) | the abi row of the object's architecture whose conventions the object follows, as `-mabi=lp64d` names riscv64's, the convention facts the builder cannot know |
| [`state_spelled`](#state_spelled) | trait `t` stated of the object by its source as `state` states it, spelled by the format's attribute tag `tag` and the value `written` it maps from, which the listing restates it by |
| [`said_count`](#said_count) | how many traits the source stated |
| [`said_spelled`](#said_spelled) | how the source spelled the `k`-th trait it stated, none for one stated by no attribute tag |
| [`raised_count`](#raised_count) | how many sections the format holds its traits in the source wrote |
| [`raised_at`](#raised_at) | the `k`-th section the format holds its traits in the source wrote, in the order it opened them |
| [`said_on`](#said_on) | what the source stated on `x`, none when it stated nothing |
| [`raise_all`](#raise_all) | every trait the sections the format holds the traits in state, raised from the bytes the source wrote in them, stated as the source states a trait (`state`), so a trait another owner states must agree with it |
| [`state_traits`](#state_traits) | every axis of the architecture stated on `o` by its owner: one the set derives by its row, a convention by the caller's abi row, a fixed one by the architecture row, and one the source may state by its last statement or else the set's default or the choice the selection makes |

---

## Functions

### attribute

```mach
pub fun attribute(b: *Builder, tag: mink.format.contract.Tag) res[opt[*mink.catalog.trait.Axis], Refusal]
```

the axis of the object's architecture the attribute `tag` names in its format, none when it names none, as risc-v's
`stack_align` or 4 names riscv-stack-align on elf

### setting

```mach
pub fun setting(b: *Builder, x: *mink.catalog.trait.Axis, v: mink.format.contract.Written) res[mink.catalog.trait.Setting, Refusal]
```

the setting the value `v` written for the attribute that encodes `x` states on it in the object's format, as risc-v's
`atomic_abi, 1` states a6c. a text is borrowed from where `v` lies

### spells_selection

```mach
pub fun spells_selection(b: *Builder, x: *mink.catalog.trait.Axis) bool
```

whether the set states `x` as the object's selection's spelling, so a statement of it names a selection

### state

```mach
pub fun state(b: *Builder, t: mink.catalog.trait.Trait) err[Refusal]
```

trait `t` stated of the object by its source, as risc-v's `.attribute stack_align, 16`, a later statement on the same
axis taking its place. a text is copied, so its bytes need only outlive the call. a trait has one owner, so the source
holds an axis of the source class, and a convention the caller's abi row leaves unstated. an axis another owner
states is taken only at the value it states, as `.attribute arch` naming the object's own selection, and refused at
another

### view

```mach
pub fun view(b: *Builder) *masc.core.state.Context
```

the context what is emitted next is written under, which admits and encodes it

### traits

```mach
pub fun traits(b: *Builder, abi: *mink.catalog.arch.Abi) err[Refusal]
```

the abi row of the object's architecture whose conventions the object follows, as `-mabi=lp64d` names riscv64's, the
convention facts the builder cannot know. it is named once, before the source states a trait, and an object of an
architecture with abi rows that names none is refused at finish

### state_spelled

```mach
pub fun state_spelled(b: *Builder, t: mink.catalog.trait.Trait, tag: mink.format.contract.Tag, written: mink.format.contract.Written) err[Refusal]
```

trait `t` stated of the object by its source as `state` states it, spelled by the format's attribute tag `tag` and the
value `written` it maps from, which the listing restates it by

### said_count

```mach
pub fun said_count(b: *Builder) usize
```

how many traits the source stated

### said_spelled

```mach
pub fun said_spelled(b: *Builder, k: usize) opt[Spelled]
```

how the source spelled the `k`-th trait it stated, none for one stated by no attribute tag

### raised_count

```mach
pub fun raised_count(b: *Builder) usize
```

how many sections the format holds its traits in the source wrote

### raised_at

```mach
pub fun raised_at(b: *Builder, k: usize) TraitSection
```

the `k`-th section the format holds its traits in the source wrote, in the order it opened them

### said_on

```mach
pub fun said_on(b: *Builder, x: *mink.catalog.trait.Axis) opt[*Said]
```

what the source stated on `x`, none when it stated nothing. the source states few traits, each axis once

### raise_all

```mach
pub fun raise_all(b: *Builder) err[Refusal]
```

every trait the sections the format holds the traits in state, raised from the bytes the source wrote in them, stated
as the source states a trait (`state`), so a trait another owner states must agree with it. bytes that state no trait
the format maps are refused, carrying the format's refusal, which names what no row maps

### state_traits

```mach
pub fun state_traits(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every axis of the architecture stated on `o` by its owner: one the set derives by its row, a convention by the caller's
abi row, a fixed one by the architecture row, and one the source may state by its last statement or else the set's
default or the choice the selection makes. an axis the format requires that no owner states is refused naming it

