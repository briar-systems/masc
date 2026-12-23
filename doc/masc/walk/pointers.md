[masc](../README.md) / [walk](README.md) / **pointers**

# masc.walk.pointers

what the walk knows of where a register or a stored pointer points

Source: [`src/walk/pointers.mach`](../../../src/walk/pointers.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`pinned`](#pinned) | whether the walk places the extent `h` in an object it names: off a symbol's address, or in the frame off the stack pointer's value on entry |
| [`names_touch`](#names_touch) | whether access seed `a` names touch `t` |
| [`take_seed`](#take_seed) | touch `t` of the instruction walked seeded by the access seeds naming it, secret when any of them is, placed or not: a store follows its seed wherever it writes, and a read the walk places follows its extents (`reads_secret`) |
| [`carry_pointers`](#carry_pointers) | the statements `ins`, at `at`, makes under `r` of the registers it writes, into `w.stating`: the one a pointer seed at `at` states of the register it resolved, where its slot holds what the binding states (`bound_intact`), and one for each register it writes as a relation of its row states it, from a register whose value under `r` a pointer seed states plus what a public operand adds, as the base an access writes back or an offset added to the pointer: an address off it reaches the storage the seed's does, as an access off the seeded value at that offset or index would, the language leaving one past that storage undefined |
| [`resolve_pointers`](#resolve_pointers) | the register row each pointer seed at `at` names resolved from `ins`, once `w.touches` holds its touches: the one register it writes and does not read, as wide as the stack pointer, where its one access reads and writes nothing |
| [`stated_of`](#stated_of) | whether `p` holds the pointer statement `x` already |
| [`state_pointers`](#state_pointers) | the pointer statements of `p` after the instruction walked at `at`, as `apply` left it: those it makes (`w.stating`) added, each kept once its register is written again, as an extent off a register a relation moved from it is named off the value it was moved from, the frame extents an inline block's store wrote rebound, or every slot that is not private for one the walk does not place in the frame, as for a call `callee` that writes memory, and a rebound extent a store of the compiler's own covers exactly bound again, as it stores a value of its local's type |
| [`rebind`](#rebind) | `h` added to the frame extents `p` holds rebound, unless one holds every byte of it already |
| [`lands_on_frame`](#lands_on_frame) | whether touch `t` of an inline block's instruction writes a slot the frame code saves a register in, which the epilogue restores into the register its caller keeps a value in |
| [`unwritten`](#unwritten) | whether touch `t`, which the walk places in the frame and no access seed states, reads bytes below the stack pointer's value on entry the function has not written, which may hold what an earlier call left, a secret among it: where no store of the function's own placed exactly there wrote them, nor a declassify point made them public |
| [`wrote`](#wrote) | the frame bytes store `t` writes into what `p` holds the function wrote: the bytes it places exactly, or the whole range of a store a within seed places, which its loop writes every byte of before it leaves |
| [`unstated`](#unstated) | whether a store of a secret through touch `t`, which no access seed or pointer seed states, is refused: one the walk places in the frame follows the extent rule, as one off a symbol does into a global a seed states secret, and every other is memory whose secrecy nothing states, which a type may call public |
| [`mark_overlapping`](#mark_overlapping) | register row `row` and every row sharing storage with it marked in `into`, one bit per row |
| [`inlined`](#inlined) | whether an inline seed names the instruction starting at `at` |

---

## Functions

### pinned

```mach
pub fun pinned(w: *Walk, h: *Held) bool
```

whether the walk places the extent `h` in an object it names: off a symbol's address, or in the frame off the stack
pointer's value on entry

### names_touch

```mach
pub fun names_touch(w: *Walk, a: *Access, t: *Touch) bool
```

whether access seed `a` names touch `t`

### take_seed

```mach
pub fun take_seed(w: *Walk, p: *Point, t: *Touch)
```

touch `t` of the instruction walked seeded by the access seeds naming it, secret when any of them is, placed or not:
a store follows its seed wherever it writes, and a read the walk places follows its extents (`reads_secret`). one no
access seed names, which the walk places off no symbol and in no frame slot, takes the statement a pointer seed makes
under `p` of the register value it is off (`pointee`)

### carry_pointers

```mach
pub fun carry_pointers(w: *Walk, r: *Point, at: usize, ins: *masc.codec.Decoded) err[std.allocator.Error]
```

the statements `ins`, at `at`, makes under `r` of the registers it writes, into `w.stating`: the one a pointer seed
at `at` states of the register it resolved, where its slot holds what the binding states (`bound_intact`), and one for
each register it writes as a relation of its row states it, from a register whose value under `r` a pointer seed
states plus what a public operand adds, as the base an access writes back or an offset added to the pointer: an
address off it reaches the storage the seed's does, as an access off the seeded value at that offset or index would,
the language leaving one past that storage undefined

### resolve_pointers

```mach
pub fun resolve_pointers(w: *Walk, at: usize, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint)
```

the register row each pointer seed at `at` names resolved from `ins`, once `w.touches` holds its touches: the one
register it writes and does not read, as wide as the stack pointer, where its one access reads and writes nothing.
an instruction of any other shape leaves the seed naming no row, so it states nothing

### stated_of

```mach
pub fun stated_of(p: *Point, x: *Pointed) bool
```

whether `p` holds the pointer statement `x` already

### state_pointers

```mach
pub fun state_pointers(w: *Walk, p: *Point, at: usize, fp: *masc.core.footprint.Footprint, callee: *Call) err[std.allocator.Error]
```

the pointer statements of `p` after the instruction walked at `at`, as `apply` left it: those it makes (`w.stating`)
added, each kept once its register is written again, as an extent off a register a relation moved from it is named
off the value it was moved from, the frame extents an inline block's store wrote rebound, or every slot that is not
private for one the walk does not place in the frame, as for a call `callee` that writes memory, and a rebound extent
a store of the compiler's own covers exactly bound again, as it stores a value of its local's type

### rebind

```mach
pub fun rebind(p: *Point, h: Held) res[bool, std.allocator.Error]
```

`h` added to the frame extents `p` holds rebound, unless one holds every byte of it already

| Parameter | |
| :--- | :--- |
| **returns** | whether they changed |

### lands_on_frame

```mach
pub fun lands_on_frame(w: *Walk, t: *Touch) bool
```

whether touch `t` of an inline block's instruction writes a slot the frame code saves a register in, which the epilogue
restores into the register its caller keeps a value in. a touch past the function's own frame, or at an offset or of
a length the walk does not know, is placed nowhere already (`confine`)

### unwritten

```mach
pub fun unwritten(w: *Walk, p: *Point, t: *Touch) bool
```

whether touch `t`, which the walk places in the frame and no access seed states, reads bytes below the stack
pointer's value on entry the function has not written, which may hold what an earlier call left, a secret among it:
where no store of the function's own placed exactly there wrote them, nor a declassify point made them public. an inline
block's touch past the function's own frame is placed nowhere already (`confine`), and what the convention passes
above it, its incoming arguments, is seeded as its declaration states. an access the producer states reads what its
extents hold, as the type it reads through says what the bytes are. one off the aligned origin is below the entry
stack pointer wherever its span reaches below it, and no part of it is taken as above

### wrote

```mach
pub fun wrote(w: *Walk, p: *Point, t: *Touch) err[std.allocator.Error]
```

the frame bytes store `t` writes into what `p` holds the function wrote: the bytes it places exactly, or the whole
range of a store a within seed places, which its loop writes every byte of before it leaves

### unstated

```mach
pub fun unstated(w: *Walk, t: *Touch) bool
```

whether a store of a secret through touch `t`, which no access seed or pointer seed states, is refused: one the walk
places in the frame follows the extent rule, as one off a symbol does into a global a seed states secret, and every
other is memory whose secrecy nothing states, which a type may call public

### mark_overlapping

```mach
pub fun mark_overlapping(w: *Walk, row: u32, into: *u64) err[std.allocator.Error]
```

register row `row` and every row sharing storage with it marked in `into`, one bit per row

### inlined

```mach
pub fun inlined(w: *Walk, at: usize) bool
```

whether an inline seed names the instruction starting at `at`

