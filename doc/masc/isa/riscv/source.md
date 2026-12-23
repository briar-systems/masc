[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **source**

# masc.isa.riscv.source

the risc-v set's assembly source dialect

the widths of its data directives, and its directives: the `.option` rows
that narrow, widen or restate the selection a statement is written under,
save and restore it and choose the position mode, `.attribute`, which
states the object's attributes by tag, and `.insn`, which states an
instruction by its encoding, with the length encoding a raw form of it and
the disassembler read.

each format of `.insn` is a row of its own over the catalog's unit field kind, never a
row of the catalog, and its template is its text after `.insn`. the formats,
their operand order and the ranges of their fields are those of the
riscv-asm-manual's `.insn` formats. a compressed format's immediate is the
raw field in bit order, and a branch or jump target takes the layout
and relocation of the catalog's own branch or jump of that format. the raw
forms state the whole encoding as one value, of a length the set's length
encoding must agree with, an integer up to 64 bits and a literal number of
80 to 176 bits past them, and a 2 byte one, like
every compressed format, needs c or zca.

a register is any of the x, f and v registers, or x8 to x15 and f8 to f15
where a compressed field has three bits, whatever the view, so
`.insn r 0x53, 0, 0, fa0, fa1, fa2` assembles under rv64i, and the format's
register operand states it as `unviewed`. nothing states what an encoding does, so every format's effect is the
opaque one: it may read and write every register, read and write memory,
and jump anywhere or fall through, and it surely touches no register, so the
walks hold it to no register the selection lacks.

Source: [`src/isa/riscv/source.mach`](../../../../src/isa/riscv/source.mach)

Uses types from [`masc.core.effect`](../../core/effect.md), [`masc.core.source`](../../core/source.md), [`masc.core.state`](../../core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Opcode`](#opcode) | `rec` | a name `.insn` reads an opcode operand by, and the opcode it names |
| [`Opcodes`](#opcodes) | `rec` | opcodes as a pointer to static rows and a count |

| Functions | |
| :--- | :--- |
| [`parcel`](#parcel) | the code at `at` by its length encoding under `ctx`, a reserved longer encoding a parcel at a time, the bytes left when fewer |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPAQUE` | `masc.core.effect.Effect` | `effect.Effect{...}` | what an encoding no row states does: anything, its registers opaque, since no operand value decides them |
| `OPCODES` | `Opcodes` | `Opcodes{...}` |  |
| `QUADRANTS` | `Opcodes` | `Opcodes{...}` |  |
| `ALL` | `masc.core.source.Formats` | `source.Formats{...}` | the formats of risc-v's instruction directive |
| `SOURCE` | `masc.core.source.Source` | `source.Source{...}` |  |

## Types

### Opcode

```mach
pub rec Opcode {
    name:  str;
    value: i64;
}
```

a name `.insn` reads an opcode operand by, and the opcode it names

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name, read without regard to case |
| `value` | `i64` | the opcode |

### Opcodes

```mach
pub rec Opcodes {
    at:  *Opcode;
    len: u32;
}
```

opcodes as a pointer to static rows and a count

## Functions

### parcel

```mach
pub fun parcel(ctx: *masc.core.state.Context, data: *u8, len: usize, at: usize) usize
```

the code at `at` by its length encoding under `ctx`, a reserved longer encoding a parcel at a time, the bytes left
when fewer

