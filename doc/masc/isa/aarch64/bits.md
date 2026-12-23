[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **bits**

# masc.isa.aarch64.bits

a range of an instruction's bits, the position an aarch64 dispatch key reads

its own module so the generated key table and the key module both name it

Source: [`src/isa/aarch64/bits.mach`](../../../../src/isa/aarch64/bits.mach)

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

