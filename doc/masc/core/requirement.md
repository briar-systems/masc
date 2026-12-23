[masc](../README.md) / [core](README.md) / **requirement**

# masc.core.requirement

what a selection and the state code runs under must hold for something to exist

the leaf the extension catalog, the state axes and the diagnostic all build
on, so a refusal can carry the requirement it names without depending on
the catalog. a requirement is stated over atoms: an atom is an extension of
the catalog, by its row, or a value of one of the set's state axes, which
number on from the catalog's last row axis by axis, so one requirement
names both what the processor implements and what the code runs under.

Source: [`src/core/requirement.mach`](../../../src/core/requirement.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Id`](#id) | `def` | an atom: an extension by its row in its catalog, or a state value numbered on from the catalog's extensions |
| [`Ids`](#ids) | `rec` | atoms as a pointer to static ids and a count, so a static row can hold a list |
| [`Alternative`](#alternative) | `rec` | one way to meet a requirement: every atom of `all` held and none of `none` |
| [`Requirement`](#requirement) | `rec` | what a selection and its state must hold for something to exist, as alternatives: admitted when any one alternative holds, and always admitted when there are none |
| [`Atom`](#atom) | `rec` | an atom by the value a format states it by, as spir-v's capability by the value OpCapability states it by and a core version by its header word |
| [`Atoms`](#atoms) | `rec` | atoms by value as a pointer to static rows and a count |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_IDS` | `Ids` | `Ids{...}` |  |
| `NO_ALTERNATIVES` | `Requirement` | `Requirement{...}` | the requirement of something every selection admits |

## Types

### Id

```mach
pub def Id: u32
```

an atom: an extension by its row in its catalog, or a state value numbered on from the catalog's extensions

### Ids

```mach
pub rec Ids {
    at:  *Id;
    len: u32;
}
```

atoms as a pointer to static ids and a count, so a static row can hold a list

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Id` | the first id, nil when the list is empty |
| `len` | `u32` | how many ids the list holds |

### Alternative

```mach
pub rec Alternative {
    all:  Ids;
    none: Ids;
}
```

one way to meet a requirement: every atom of `all` held and none of `none`

| Field | Type | |
| :--- | :--- | :--- |
| `all` | `Ids` | the atoms that must all be held |
| `none` | `Ids` | the atoms none of which may be held, as a row that exists only without an extension |

### Requirement

```mach
pub rec Requirement {
    at:  *Alternative;
    len: u32;
}
```

what a selection and its state must hold for something to exist, as alternatives: admitted when any one alternative
holds, and always admitted when there are none

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Alternative` | the first alternative, nil when there are none |
| `len` | `u32` | how many alternatives there are |

### Atom

```mach
pub rec Atom {
    value: u64;
    id:    Id;
}
```

an atom by the value a format states it by, as spir-v's capability by the value OpCapability states it by and a core
version by its header word

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u64` | the value |
| `id` | `Id` | the atom |

### Atoms

```mach
pub rec Atoms {
    at:  *Atom;
    len: u32;
}
```

atoms by value as a pointer to static rows and a count

