[masc](../README.md) / [disasm](README.md) / **sites**

# masc.disasm.sites

a function an object file holds, as the constant-time walk reads it

the bytes an object holds are not the code that runs: the link fills each field a relocation patches, and until then
a jump's field sends it anywhere, as back to its own start. so a function is read here with its relocations: each jump
inside it written with the distance the link gives it, each jump that leaves it marked as leaving, and every other
field the link fills given a site, so the walk takes nothing it holds for a value.

Source: [`src/disasm/sites.mach`](../../../src/disasm/sites.mach)

Uses types from [`masc.core.set`](../core/set.md), [`masc.core.state`](../core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Body`](#body) | `rec` | what the walk reads of a function an object holds |

| Functions | |
| :--- | :--- |
| [`body_dnit`](#body_dnit) | the storage of `b` given back |
| [`body_init`](#body_init) | the machine code of the function of `size` bytes at `place` in `o`, which its section's bytes hold, read into `out` for the walk |

---

## Types

### Body

```mach
pub rec Body {
    bytes: std.collections.vector.Vector[u8];
    sites: std.collections.vector.Vector[Site];
}
```

what the walk reads of a function an object holds

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `std.collections.vector.Vector[u8]` | the function's bytes, each jump to a place in it holding the distance the link gives it |
| `sites` | `std.collections.vector.Vector[Site]` | a site for each operand a relocation fills, in ascending offset. each names no symbol, so the walk places no address by one and an access through it stays one the walk does not place |

## Functions

### body_dnit

```mach
pub fun body_dnit(b: *Body)
```

the storage of `b` given back

### body_init

```mach
pub fun body_init(a: *std.allocator.Allocator, s: *masc.core.set.Set, ctx: *masc.core.state.Context, o: *mink.model.object.Object, place: mink.model.object.Place, size: usize, out: *Body) res[opt[Unread], std.allocator.Error]
```

the machine code of the function of `size` bytes at `place` in `o`, which its section's bytes hold, read into `out`
for the walk. the instructions control reaches are read, by every way a branch may go, so data among the code is not
taken for instructions and no relocation the walk could reach is missed. code no row decodes is left for the walk to
answer

| Parameter | |
| :--- | :--- |
| `a` | the allocator `out` is held in |
| `s` | the set the code is encoded in |
| `ctx` | the context the walk reads it under |
| `o` | the object |
| `place` | where the function starts |
| `size` | its bytes |
| `out` | the function read, `body_dnit` gives it back, and holding nothing unless the answer is none |
| **returns** | none, or the relocation the walk cannot read the function past, or the allocator's refusal |

