[masc](../README.md) / [walk](README.md) / **access**

# masc.walk.access

which touches of the instruction walked its access and within seeds name, and what a touch reads

Source: [`src/walk/access.mach`](../../../src/walk/access.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.ct`](../core/ct.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`accessed`](#accessed) | whether each access seed and within seed at the instruction walked names one of its touches, placed or not |
| [`reads_secret`](#reads_secret) | whether touch `t` reads what may hold a secret under `p`: what the extents say for one the walk places, whatever its seed states, else what its access seed states, else a secret but where a declassify point made it public |
| [`touches`](#touches) | the memory accesses of `ins` gathered into `w.touches`: each its footprint states, then each memory operand none of them names and no relation takes as the address it forms, as lea's |

---

## Functions

### accessed

```mach
pub fun accessed(w: *Walk) bool
```

whether each access seed and within seed at the instruction walked names one of its touches, placed or not

### reads_secret

```mach
pub fun reads_secret(w: *Walk, p: *Point, t: *Touch) bool
```

whether touch `t` reads what may hold a secret under `p`: what the extents say for one the walk places, whatever its
seed states, else what its access seed states, else a secret but where a declassify point made it public

### touches

```mach
pub fun touches(w: *Walk, p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint) res[opt[masc.core.ct.Refusal], std.allocator.Error]
```

the memory accesses of `ins` gathered into `w.touches`: each its footprint states, then each memory operand none of
them names and no relation takes as the address it forms, as lea's. a secret in what forms an address or a value
popped as one, or in what decides its count of elements, is refused, a lea's included

