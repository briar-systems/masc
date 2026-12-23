[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **bits**

# masc.isa.riscv.bits

a range of an instruction's bits, the position a risc-v dispatch key reads

its own module so the generated key table and the key module both name it

Source: [`src/isa/riscv/bits.mach`](../../../../src/isa/riscv/bits.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Position`](#position) | `rec` | bits `lo` to `lo + len - 1` of an instruction |

---

## Types

### Position

```mach
pub rec Position {
    lo:  u8;
    len: u8;
}
```

bits `lo` to `lo + len - 1` of an instruction

