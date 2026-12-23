[masc](../README.md) / [walk](README.md) / **banks**

# masc.walk.banks

the secrecy of register banks and of the bytes a store takes from them

Source: [`src/walk/banks.mach`](../../../src/walk/banks.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`reach_banks`](#reach_banks) | a write through register row `row`, which the walk holds whole, of a value that may hold a secret where `secret` says, applied to the banks it shares storage with in `after`, each reached marked in `reached`, read under `p` as `apply` reads a bank |
| [`store_bytes`](#store_bytes) | the store through touch `t` a relation states each byte of applied to `p`: each run of bytes that may hold a secret held, each other run made public where the walk places it exactly, and every byte written where it places the store exactly in the frame |
| [`spreads`](#spreads) | the registers `ins` writes by a relation stating each byte into `w.valued`, with what they take under `p`, and what its store relation stores into `w.storing` |
| [`valued_of`](#valued_of) | whether a register the instruction walked writes takes the bytes `w.valued` holds for it, and those bytes |
| [`storing`](#storing) | whether the one store of the instruction walked writes through touch `t` by a relation stating each byte |
| [`stored_bytes`](#stored_bytes) | the bytes the one store of the instruction walked writes through touch `t` that may hold a secret, by its store relation, none where no relation states the store, it makes another write, or the walk does not know its length |

---

## Functions

### reach_banks

```mach
pub fun reach_banks(w: *Walk, p: *Point, fp: *masc.core.footprint.Footprint, row: u32, secret: bool, after: *u8, reached: *u64) err[std.allocator.Error]
```

a write through register row `row`, which the walk holds whole, of a value that may hold a secret where `secret`
says, applied to the banks it shares storage with in `after`, each reached marked in `reached`, read under `p` as
`apply` reads a bank

### store_bytes

```mach
pub fun store_bytes(w: *Walk, p: *Point, t: *Touch) err[std.allocator.Error]
```

the store through touch `t` a relation states each byte of applied to `p`: each run of bytes that may hold a secret
held, each other run made public where the walk places it exactly, and every byte written where it places the
store exactly in the frame. a store placed nowhere holding a secret byte may put it anywhere a statement types
secret, as any such store does

### spreads

```mach
pub fun spreads(w: *Walk, p: *Point, ins: *masc.codec.Decoded) err[std.allocator.Error]
```

the registers `ins` writes by a relation stating each byte into `w.valued`, with what they take under `p`, and what
its store relation stores into `w.storing`

### valued_of

```mach
pub fun valued_of(w: *Walk, row: u32) opt[u64]
```

whether a register the instruction walked writes takes the bytes `w.valued` holds for it, and those bytes

### storing

```mach
pub fun storing(w: *Walk, t: *Touch) bool
```

whether the one store of the instruction walked writes through touch `t` by a relation stating each byte

### stored_bytes

```mach
pub fun stored_bytes(w: *Walk, t: *Touch) opt[u64]
```

the bytes the one store of the instruction walked writes through touch `t` that may hold a secret, by its store
relation, none where no relation states the store, it makes another write, or the walk does not know its length

