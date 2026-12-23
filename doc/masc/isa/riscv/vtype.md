[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **vtype**

# masc.isa.riscv.vtype

the risc-v vector type, as vsetvli and vsetivli set it and the vtype csr holds it

a consumer that chooses a vector type states it as a `Vtype` and asks
`grouping` how many registers each operand of a row covers under it and a
context, which constraint.violated reads. the context's view resolves the
implementation bounds the grouping needs: ELEN, the narrowest element width
and VLEN, as the register file's quantities. the encoding is "csr:vtype[] encoding" in the
riscv-isa-manual at 36fdac54a526 (src/unpriv/vector-common.adoc): vlmul in
bits 2 to 0, vsew in bits 5 to 3, vta in bit 6 and vma in bit 7. the text
is the vendor syntax's, `e32, m2, ta, ma`, every field after the element
width optional and each read without regard to case.

Source: [`src/isa/riscv/vtype.mach`](../../../../src/isa/riscv/vtype.mach)

Uses types from [`masc.core.constraint`](../../core/constraint.md), [`masc.core.row`](../../core/row.md), [`masc.core.state`](../../core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Vtype`](#vtype) | `rec` | a vector type |
| [`Read`](#read) | `rec` | a vector type read from text |

| Functions | |
| :--- | :--- |
| [`encode`](#encode) | the bits of `v`'s encoding, none when it names a width or multiplier no encoding has |
| [`decode`](#decode) | the vector type encoded as `bits`, none for a reserved encoding: vlmul 4, vsew 4 to 7, or any bit past vma |
| [`read`](#read-1) | the vector type `text` starts with, written `e32, m2, ta, ma` with every field after the element width optional, an absent field m1, tu or mu, and each read without regard to case |
| [`bounds`](#bounds) | the implementation bounds of a vector state under `ctx`, the vector type's element width and multiplier unset: element widths of SEW_MIN to ELEN, multipliers of SEW_MIN/ELEN to 8, and the least VLEN the context's view admits |
| [`grouping`](#grouping) | how many registers each operand of row `r` covers under `v` and the context `ctx`: constraint.Grouped.state when `v` has no encoding or sets a width or multiplier the context's implementation bounds reserve, and the first operand whose groups `v` reserves when one has |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SEW_NAMES` | `[4]str` | `[4]str{...}` | the names of the element widths by vsew |
| `LMUL_NAMES` | `[8]str` | `[8]str{...}` | the names of the multipliers by vlmul, the reserved vlmul 4 empty |

## Types

### Vtype

```mach
pub rec Vtype {
    sew:  u16;
    lmul: i8;
    ta:   bool;
    ma:   bool;
}
```

a vector type

| Field | Type | |
| :--- | :--- | :--- |
| `sew` | `u16` | the selected element width in bits, 8, 16, 32 or 64 |
| `lmul` | `i8` | the register group multiplier as a power of two exponent, -3 for 1/8 to 3 for 8 |
| `ta` | `bool` | whether tail elements are agnostic, undisturbed otherwise |
| `ma` | `bool` | whether inactive elements are agnostic, undisturbed otherwise |

### Read

```mach
pub rec Read {
    vtype: Vtype;
    len:   usize;
}
```

a vector type read from text

| Field | Type | |
| :--- | :--- | :--- |
| `vtype` | `Vtype` | the vector type |
| `len` | `usize` | the bytes of the text it covers |

## Functions

### encode

```mach
pub fun encode(v: Vtype) opt[u64]
```

the bits of `v`'s encoding, none when it names a width or multiplier no encoding has

### decode

```mach
pub fun decode(bits: u64) opt[Vtype]
```

the vector type encoded as `bits`, none for a reserved encoding: vlmul 4, vsew 4 to 7, or any bit past vma

### read

```mach
pub fun read(text: View) opt[Read]
```

the vector type `text` starts with, written `e32, m2, ta, ma` with every field after the element width optional, an
absent field m1, tu or mu, and each read without regard to case. none when it starts with no element width

### bounds

```mach
pub fun bounds(ctx: *masc.core.state.Context) masc.core.constraint.State
```

the implementation bounds of a vector state under `ctx`, the vector type's element width and multiplier unset: element
widths of SEW_MIN to ELEN, multipliers of SEW_MIN/ELEN to 8, and the least VLEN the context's view admits. ELEN is its
most where the selection fixes none

### grouping

```mach
pub fun grouping(r: *masc.core.row.Row, v: Vtype, ctx: *masc.core.state.Context) masc.core.constraint.Grouped
```

how many registers each operand of row `r` covers under `v` and the context `ctx`: constraint.Grouped.state when `v`
has no encoding or sets a width or multiplier the context's implementation bounds reserve, and the first operand whose
groups `v` reserves when one has

