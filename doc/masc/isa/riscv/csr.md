[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **csr**

# masc.isa.riscv.csr

the risc-v control and status registers as an id space

a csr instruction names its register by a twelve bit number, and any number
encodes, named or not, so the operand is an id of this space rather than an
enumeration, which would refuse the unnamed ones. the generated table holds
every csr riscv-opcodes names, sorted by name for the parser, and an index
of them sorted by number for the printer. a csr that exists only at rv32,
as the high halves of the counters, requires rv32.

Source: [`src/isa/riscv/csr.mach`](../../../../src/isa/riscv/csr.mach)

Uses types from [`masc.core.requirement`](../../core/requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Csr`](#csr) | `rec` | one named csr |
| [`Csrs`](#csrs) | `rec` | csrs as a pointer to static csrs and a count |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SPACE` | `u16` | `0` | the id space a csr operand names |
| `NO_CSRS` | `Csrs` | `Csrs{...}` |  |

## Types

### Csr

```mach
pub rec Csr {
    name:     str;
    number:   u32;
    requires: masc.core.requirement.Requirement;
}
```

one named csr

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name |
| `number` | `u32` | its twelve bit number |
| `requires` | `masc.core.requirement.Requirement` | the extensions under which it exists |

### Csrs

```mach
pub rec Csrs {
    at:  *Csr;
    len: u32;
}
```

csrs as a pointer to static csrs and a count

