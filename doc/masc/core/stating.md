[masc](../README.md) / [core](README.md) / **stating**

# masc.core.stating

the instructions a set's builder reads as what they state of the object, never as code

a format may write some instructions of a module from what the object states rather than from its sections: mink
writes spir-v's OpCapability and OpExtension from the object's facts and OpMemoryModel from its addressing and memory
model traits, where the module's logical layout puts them, and refuses a section holding one. a set names each
operand of such an instruction and what its value states: a trait axis, at the choice the object's format maps the
value to, or a fact of a format's own key, holding the value or a literal's bytes. the builder states each on the
object in place of writing the instruction to a section, so a consumer emitting the instruction and a source spelling
it state the object alike, and the instruction is still read and observed as any other. a source axis a row states is
the source's to state by that instruction, so no default stands in for one the source leaves out.

Source: [`src/core/stating.mach`](../../../src/core/stating.mach)

Uses types from [`masc.core.row`](row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Fact`](#fact) | `rec` | a fact of a format's own, by its key in that format's rules, as spir-v's capability is key 2 of mink's spir-v rules |
| [`Stated`](#stated) | `tag` | what an operand's value states |
| [`Stating`](#stating) | `rec` | one operand of a row the builder reads as what it states |
| [`Statings`](#statings) | `rec` | statings as a pointer to static rows and a count |

| Functions | |
| :--- | :--- |
| [`states`](#states) | whether `s` reads an instruction of `r` as what it states |
| [`states_axis`](#states_axis) | whether a row of `s` states `x` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_STATINGS` | `Statings` | `Statings{...}` | the statings of a set whose instructions are all code |

## Types

### Fact

```mach
pub rec Fact {
    format: *mink.catalog.format.Format;
    key:    u32;
}
```

a fact of a format's own, by its key in that format's rules, as spir-v's capability is key 2 of mink's spir-v rules

### Stated

```mach
pub tag Stated: u8 {
    trait: *mink.catalog.trait.Axis;
    fact:  Fact;
}
```

what an operand's value states

| Case | Payload | |
| :--- | :--- | :--- |
| `trait` | `*mink.catalog.trait.Axis` | the axis, at the choice the object's format maps the value, an enumerant's or an immediate's, to |
| `fact` | `Fact` | the fact, holding an enumerant's or an immediate's value, or a literal's bytes as its data |

### Stating

```mach
pub rec Stating {
    row:     *masc.core.row.Row;
    operand: u8;
    stated:  Stated;
}
```

one operand of a row the builder reads as what it states

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row |
| `operand` | `u8` | the operand's index among the row's |
| `stated` | `Stated` | what its value states |

### Statings

```mach
pub rec Statings {
    at:  *Stating;
    len: u32;
}
```

statings as a pointer to static rows and a count

## Functions

### states

```mach
pub fun states(s: Statings, r: *masc.core.row.Row) bool
```

whether `s` reads an instruction of `r` as what it states

### states_axis

```mach
pub fun states_axis(s: Statings, x: *mink.catalog.trait.Axis) bool
```

whether a row of `s` states `x`

