[masc](../README.md) / [core](README.md) / **section_key**

# masc.core.section_key

which sections enter their key first

the assembler keys a section by its name, its comdat group's signature, the section it is ordered after and whether
its own symbol leads its selection, so a listing and a disassembly each ask of every section whether it is the first of its key. `mark_first` answers all of
them at once, by sorting the keys, in place of a scan of the sections before each one.

Source: [`src/core/section_key.mach`](../../../src/core/section_key.mach)

| Type | | |
| :--- | :--- | :--- |
| [`SectionKey`](#sectionkey) | `rec` | one section's key |

| Functions | |
| :--- | :--- |
| [`mark_first`](#mark_first) | whether no section before each of the `len` keys at `keys` claims its key, written to `first` at the key's section |

---

## Types

### SectionKey

```mach
pub rec SectionKey {
    name:    View;
    group:   opt[View];
    owner:   opt[u32];
    lone:    bool;
    section: u32;
    claims:  bool;
}
```

one section's key

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | the name it reads back with |
| `group` | `opt[View]` | the signature of its group, none for a section in none |
| `owner` | `opt[u32]` | the section it is ordered after, none for a section of no link order |
| `lone` | `bool` | whether it is under a selection its own symbol leads |
| `section` | `u32` | its index |
| `claims` | `bool` | whether it enters its key, so a later section of the key is not the first of it |

## Functions

### mark_first

```mach
pub fun mark_first(keys: *SectionKey, len: usize, first: *bool)
```

whether no section before each of the `len` keys at `keys` claims its key, written to `first` at the key's section.
the keys are reordered

