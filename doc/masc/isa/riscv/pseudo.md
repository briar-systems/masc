[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **pseudo**

# masc.isa.riscv.pseudo

the risc-v pseudo instruction whose instructions the constant it names decides: li

a respelling of one instruction is an alias of the syntax, and call, tail, lla and la are its sequence spellings,
expanded from the one table the printer and the parser read. `li` is a macro of the syntax (`riscv_syntax.MACROS`):
it expands to the instructions of `relax.Expansion`s over the rows of the catalog, found by mnemonic through the
syntax's index and admitted by the selection, and writes the shortest sequence of its alternatives that builds its
constant (`sequence`)

Source: [`src/isa/riscv/pseudo.mach`](../../../../src/isa/riscv/pseudo.mach)

Uses types from [`masc.core.operand`](../../core/operand.md), [`masc.core.register`](../../core/register.md), [`masc.core.relax`](../../core/relax.md), [`masc.core.state`](../../core/state.md), [`masc.core.syntax`](../../core/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Op`](#op) | `def` | the instructions a constant is built from, in the order they run |
| [`Step`](#step) | `rec` | one step of a constant's materialisation |
| [`Sequence`](#sequence) | `rec` | a constant's materialisation, at most eight steps, which the alternatives tried on the way may exceed |

| Functions | |
| :--- | :--- |
| [`sequence`](#sequence-1) | the sequence that builds the constant `v`, the shortest of its alternatives |
| [`li`](#li) | `li rd, v`: the constant `v` built in `rd`, `v` being any 64 bit value at rv64 and any 32 bit value, signed or not, at rv32 |
| [`expand_li`](#expand_li) | the expansion of the macro `li <0>, <1>` into `out`, false when its destination is no register, its value is not a constant, or `li` refuses it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LUI` | `Op` | `0` |  |
| `ADDI` | `Op` | `1` |  |
| `ADDIW` | `Op` | `2` |  |
| `SLLI` | `Op` | `3` |  |
| `SRLI` | `Op` | `4` |  |

## Types

### Op

```mach
pub def Op: u8
```

the instructions a constant is built from, in the order they run

| Field | Type | |
| :--- | :--- | :--- |
| `LUI` |  | the upper twenty bits |
| `ADDI` |  | an addition of a signed twelve bit immediate |
| `ADDIW` |  | the same, sign extending its 32 bit result |
| `SLLI` |  | a left shift |
| `SRLI` |  | a logical right shift |

### Step

```mach
pub rec Step {
    op:  Op;
    imm: i64;
}
```

one step of a constant's materialisation

### Sequence

```mach
pub rec Sequence {
    steps: [16]Step;
    len:   u32;
}
```

a constant's materialisation, at most eight steps, which the alternatives tried on the way may exceed

## Functions

### sequence

```mach
pub fun sequence(v: i64, rv64: bool, out: *Sequence)
```

the sequence that builds the constant `v`, the shortest of its alternatives

### li

```mach
pub fun li(ctx: *masc.core.state.Context, syntax: *masc.core.syntax.Syntax, rd: masc.core.register.Id, v: i64, out: *masc.core.relax.Expansion) bool
```

`li rd, v`: the constant `v` built in `rd`, `v` being any 64 bit value at rv64 and any 32 bit value, signed or not, at rv32

| Parameter | |
| :--- | :--- |
| **returns** | whether the selection admits every row it needs and the constant fits the width |

### expand_li

```mach
pub fun expand_li(rd: *masc.core.syntax.Reader, values: *masc.core.operand.Value, out: *masc.core.relax.Expansion) bool
```

the expansion of the macro `li <0>, <1>` into `out`, false when its destination is no register, its value is not a
constant, or `li` refuses it

