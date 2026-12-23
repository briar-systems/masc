[masc](../README.md) / [core](README.md) / **trait**

# masc.core.trait

how a set states the trait axes of its objects that it derives

mink's catalog classes each trait axis by who states it (mink.trait.Owner).
a convention axis takes its value from the abi row the caller names, as
risc-v's float abi from `-mabi=lp64d`, and a fixed axis from the
architecture row. a set holds the mapping of the classes it derives itself:
the extensions that set a selection axis, the union of views that sets a
derived one, and the value a source axis holds where the source states none.

Source: [`src/core/trait.mach`](../../../src/core/trait.mach)

Uses types from [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Selected`](#selected) | `tag` | how the selection sets a selection axis |
| [`Default`](#default) | `rec` | the value a source axis holds where the source states none, and why it holds it |
| [`Owner`](#owner) | `tag` | how the set derives an axis of the class it is of |
| [`Owned`](#owned) | `rec` | a trait axis of the set's architectures and how the set derives it |
| [`Owners`](#owners) | `rec` | owned axes as a pointer to static rows and a count |

| Functions | |
| :--- | :--- |
| [`encodes`](#encodes) | the axes format `format` encodes for `arch`, each with whether an object must state it, as `formats` answers it, appended to `out` |
| [`required`](#required) | whether `rows`, a format's encodings, require an object to state `x` |
| [`holds_traits`](#holds_traits) | whether format `format` holds the traits of an object for `arch` in the section named `name`, as elf's GNU property note and its architecture's build attributes, so what it holds is the traits' and never the source's |
| [`attribute`](#attribute) | the axis of `arch` the attribute `tag` names in format `format`, none when it names none |
| [`convention`](#convention) | the setting abi row `abi` states on `x`, none when it states none or there is no row |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_OWNERS` | `Owners` | `Owners{...}` | the owners of a set that derives no trait |

## Types

### Selected

```mach
pub tag Selected: u8 {
    flag: masc.core.requirement.Requirement;
    spelled;
}
```

how the selection sets a selection axis

| Case | Payload | |
| :--- | :--- | :--- |
| `flag` | `masc.core.requirement.Requirement` | set when the selection meets the requirement and clear otherwise, as risc-v's tso is set with ztso |
| `spelled` |  | the selection's own spelling in the set's syntax with each member's revision, a text, as risc-v's arch |

### Default

```mach
pub rec Default {
    setting: mink.catalog.trait.Setting;
    cites:   str;
}
```

the value a source axis holds where the source states none, and why it holds it

| Field | Type | |
| :--- | :--- | :--- |
| `setting` | `mink.catalog.trait.Setting` | the value |
| `cites` | `str` | the reason, as `the compiler writes the GNU property note itself` |

### Owner

```mach
pub tag Owner: u8 {
    selection: Selected;
    derived:   masc.core.requirement.Requirement;
    source:    Default;
    chosen:    masc.core.requirement.Atoms;
    unwritten: str;
}
```

how the set derives an axis of the class it is of

| Case | Payload | |
| :--- | :--- | :--- |
| `selection` | `Selected` | an axis of mink's selection class, from the selection the caller builds the object under |
| `derived` | `masc.core.requirement.Requirement` | an axis of mink's derived class, a flag set when the union of every view the object's statements were written under meets the requirement, as risc-v's rvc is set with c or zca where an `.option arch` turns either on for a stretch of code |
| `source` | `Default` | an axis of mink's source class, its value where the source states none |
| `chosen` | `masc.core.requirement.Atoms` | an axis of mink's source class, its value where the source states none the merge of the choices the atoms the object's selection holds name, each by the value its format writes the choice by, so an ordered axis takes the widest, as spir-v's version is the highest core version the selection holds |
| `unwritten` | `str` | an axis of any class the set derives that every object leaves unstated, the reason its citation, as x86's gnu property axes, which the compiler's note states. the source states none of it either |

### Owned

```mach
pub rec Owned {
    axis:  *mink.catalog.trait.Axis;
    owner: Owner;
}
```

a trait axis of the set's architectures and how the set derives it

### Owners

```mach
pub rec Owners {
    at:  *Owned;
    len: u32;
}
```

owned axes as a pointer to static rows and a count

## Functions

### encodes

```mach
pub fun encodes(formats: *mink.format.registry.Registry, format: *mink.catalog.format.Format, arch: *mink.catalog.arch.Arch, out: *std.collections.vector.Vector[mink.format.contract.Encoded]) err[mink.base.fail.Fail]
```

the axes format `format` encodes for `arch`, each with whether an object must state it, as `formats` answers it,
appended to `out`. a format that encodes no traits is refused naming it, never read as encoding none

### required

```mach
pub fun required(rows: *std.collections.vector.Vector[mink.format.contract.Encoded], x: *mink.catalog.trait.Axis) bool
```

whether `rows`, a format's encodings, require an object to state `x`

### holds_traits

```mach
pub fun holds_traits(formats: *mink.format.registry.Registry, format: *mink.catalog.format.Format, arch: *mink.catalog.arch.Arch, name: str) res[bool, mink.base.fail.Fail]
```

whether format `format` holds the traits of an object for `arch` in the section named `name`, as elf's GNU property
note and its architecture's build attributes, so what it holds is the traits' and never the source's

### attribute

```mach
pub fun attribute(formats: *mink.format.registry.Registry, format: *mink.catalog.format.Format, arch: *mink.catalog.arch.Arch, tag: mink.format.contract.Tag) res[opt[*mink.catalog.trait.Axis], mink.base.fail.Fail]
```

the axis of `arch` the attribute `tag` names in format `format`, none when it names none

### convention

```mach
pub fun convention(abi: *mink.catalog.arch.Abi, x: *mink.catalog.trait.Axis) opt[mink.catalog.trait.Setting]
```

the setting abi row `abi` states on `x`, none when it states none or there is no row

