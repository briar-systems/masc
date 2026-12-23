[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **config**

# masc.isa.riscv.config

the risc-v configuration state: the vector type and the vector length that
vsetvli, vsetivli and vsetvl set

the state's low eight bits are the vtype csr's encoding (`masc.isa.riscv.vtype`)
and the bits above them the vector length, 0 for vlmax and UNSTATED for one no
operand value states. it is read and printed in the vendor syntax, `e32, m2,
ta, ma`, followed by `, vl 4` where the length is a count and `, vl unstated`
where it is unstated, and a vector row's operands cover the register groups
its sew and lmul make under the implementation bounds the context's view
states. vsetivli sets the vtype and the count its immediates encode, vsetvli
with x0 as its requested length and another destination sets vlmax (rvv 1.0,
section 6.2, "avl encoding"), and with any other requested length sets its
vtype and a length no operand value states. a vsetvli that keeps vl, both
registers x0, and a vsetvl, whose vtype a register holds, are undecided.
any other row the tables state writing vl, as a fault-only-first load, keeps
the vtype and leaves the length unstated ("unit-stride fault-only-first loads").

Source: [`src/isa/riscv/config.mach`](../../../../src/isa/riscv/config.mach)

Uses types from [`masc.core.config`](../../core/config.md).

| Functions | |
| :--- | :--- |
| [`length`](#length) | the vector length a state holds, 0 for vlmax and UNSTATED for one no operand value states |
| [`vtype`](#vtype) | the vtype csr's encoding a state holds |
| [`configured`](#configured) | the state of a vtype's encoding and a vector length, 0 for vlmax |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNSTATED` | `u64` | `0x00FF_FFFF_FFFF_FFFF` | the length of a state whose vl no operand value states, every bit above the vtype set |
| `HOOKS` | `masc.core.config.Hooks` | `config.Hooks{...}` | the vector type as risc-v's configuration state |

## Functions

### length

```mach
pub fun length(s: masc.core.config.State) u64
```

the vector length a state holds, 0 for vlmax and UNSTATED for one no operand value states

### vtype

```mach
pub fun vtype(s: masc.core.config.State) u64
```

the vtype csr's encoding a state holds

### configured

```mach
pub fun configured(vt: u64, vl: u64) masc.core.config.State
```

the state of a vtype's encoding and a vector length, 0 for vlmax

