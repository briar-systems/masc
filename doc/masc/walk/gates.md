[masc](../README.md) / [walk](README.md) / **gates**

# masc.walk.gates

the instructions that enter a supervisor or a monitor, as the set states them per architecture
(`set.Arch.gates`), which the walk takes for calls of a callee nothing checks

Source: [`src/walk/gates.mach`](../../../src/walk/gates.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.set`](../core/set.md).

| Functions | |
| :--- | :--- |
| [`gate_of`](#gate_of) | the gate `ins` enters on the architecture the walk's context enters, none for an instruction entering none |
| [`hands_secret`](#hands_secret) | whether a register `gate` reads may hold a secret under `p` |

---

## Functions

### gate_of

```mach
pub fun gate_of(w: *Walk, ins: *masc.codec.Decoded) opt[*masc.core.set.Gate]
```

the gate `ins` enters on the architecture the walk's context enters, none for an instruction entering none

### hands_secret

```mach
pub fun hands_secret(w: *Walk, p: *Point, gate: *masc.core.set.Gate) bool
```

whether a register `gate` reads may hold a secret under `p`

