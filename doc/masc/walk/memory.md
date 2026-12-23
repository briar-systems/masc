[masc](../README.md) / [walk](README.md) / **memory**

# masc.walk.memory

the extents of memory a point holds as secret or public

Source: [`src/walk/memory.mach`](../../../src/walk/memory.mach)

| Functions | |
| :--- | :--- |
| [`symbolic`](#symbolic) | whether `h` is off a symbol's address |
| [`in_frame`](#in_frame) | whether the walk places `h` in the frame, off the stack pointer's value on entry or off the aligned origin, or in code of a typed stream off the value of the entry the frame statements state holds the frame's base (`Origin.base`) |
| [`span`](#span) | the bytes off the stack pointer's value on entry extent `h`, in the frame and of known offset and length, may cover |
| [`located`](#located) | whether the walk places `h`: off a register's value or a symbol's address |
| [`exact`](#exact) | whether the walk places every byte of `h` at an offset and of a length it knows off one register's value, so a store there leaves exactly those bytes holding what it wrote |
| [`hold`](#hold) | `h` added to what `p` holds, as `holds` adds it |
| [`holds`](#holds) | `h` added to what `p` holds unless an extent it holds already holds every byte of it, and joined into one it overlaps or meets of the same register's version or symbol, which together hold exactly the bytes the two did, so a run of stores holds one extent and not one per store |
| [`gather`](#gather) | `h` added to the extents of `v` whose bytes alone matter, joined into one it meets |
| [`may_alias`](#may_alias) | whether `held` and `at` may share a byte: only extents of one version of one register, or off one symbol, both of known offset and length, are known apart, when they do not overlap, and extents off two symbols or a symbol and its got slot always are, as are one off a symbol and one in the frame or stated to hold no global's bytes, and one off the stack pointer's value on entry and one off the aligned origin, both of known offset and length, are where their spans do not overlap |
| [`inside`](#inside) | whether every byte of `inner` is one of `outer`: both of one version of one register, or off one symbol, and of known offset and length |
| [`off_unknown`](#off_unknown) | `h` known only to lie off its base's value, as a register deciding its offset leaves it, unless it is placed nowhere |
| [`unpublish`](#unpublish) | the extents `p` knows public taken out where a secret stored at `at` may reach them, every one for an address the walk does not place but a private one |
| [`unpublish_untyped`](#unpublish_untyped) | `unpublish` of a callee's write at `at`, keeping the extents a typed frame extent holds, where no callee's write puts a secret (`is_typed`) |
| [`is_private`](#is_private) | whether every byte of `at` is one of a private extent of `w`, so no access the walk does not place exactly in the frame reaches it |
| [`covered`](#covered) | whether every byte of `at` is one of an extent of `of`, the bytes possibly across several |
| [`privately_apart`](#privately_apart) | whether `x` and `y` are known apart by a private extent: one lies within one and the walk does not place the other in the frame where it may reach it, so whatever else may alias the two may not |
| [`is_typed`](#is_typed) | whether every byte of `at` is one of a typed frame extent of `w` that holds what its statement says under `p`: no secret at an address the walk does not place is typed by no statement |
| [`typed_read`](#typed_read) | whether extent `at`, which a callee may read, holds a secret under `p` only in storage a statement types secret (`typed_held`): in the frame, within locals whose type the producer states, and no byte of it a typed extent holds holding one, as `at` may span a local's public and secret members |
| [`typed_parts`](#typed_parts) | `typed_held` of each part of held extent `h` under `p` a call may reach, where `h` spans several frame objects: every byte of it kept, private, owned by the walk, or within a stated local and no typed extent |
| [`memory_secret`](#memory_secret) | whether memory under `p` may hold a secret a callee may read: at any address, or in a held extent that is neither private nor storage a statement types secret, which a callee reaches only through its secret type (`typed_held`) |
| [`any_secret`](#any_secret) | whether anything a callee may read under `p` may hold a secret: a register, memory (`memory_secret`) or a value of a typed stream's stack |
| [`keep_private`](#keep_private) | the extents `p` knows public kept only where they are private, as a secret made possible at every address the walk does not place in the frame leaves them |
| [`everywhere`](#everywhere) | a secret made possible at any address in `p`, none spared, at one no statement types secret |
| [`everywhere_typed`](#everywhere_typed) | a secret made possible at any address in `p`, none spared, by a store a statement types secret or by a trusted callee, whose own walk checked its stores so |
| [`rewritten`](#rewritten) | entry `k` given a new value under `p`, or any entry for none, so nothing is known any longer off the one it held: what was held off it is at an address the walk does not place, and what was kept or made public off it is known no longer |
| [`narrow`](#narrow) | the extents `spared` holds narrowed to the bytes `by` holds as well: each of either lying within one of the other, so what both spare and no more |
| [`secret_at`](#secret_at) | whether the bytes of `at` may hold a secret under `p` |
| [`secret_global`](#secret_global) | whether every byte of `at`, off a symbol, lies in a global a symbol seed states secret, one of no stated length covering every byte off its symbol |
| [`made_public`](#made_public) | whether every byte of `at` is of an extent `p` knows public, the bytes possibly across several, as a record's members each stored on its own |

---

## Functions

### symbolic

```mach
pub fun symbolic(h: *Held) bool
```

whether `h` is off a symbol's address

### in_frame

```mach
pub fun in_frame(w: *Walk, h: *Held) bool
```

whether the walk places `h` in the frame, off the stack pointer's value on entry or off the aligned origin, or in code
of a typed stream off the value of the entry the frame statements state holds the frame's base (`Origin.base`)

### span

```mach
pub fun span(w: *Walk, h: *Held) Span
```

the bytes off the stack pointer's value on entry extent `h`, in the frame and of known offset and length, may cover

### located

```mach
pub fun located(h: *Held) bool
```

whether the walk places `h`: off a register's value or a symbol's address

### exact

```mach
pub fun exact(h: *Held) bool
```

whether the walk places every byte of `h` at an offset and of a length it knows off one register's value, so a store
there leaves exactly those bytes holding what it wrote. an extent off a symbol is not, as a global's seed holds for the
whole function, and nor is one an access is known only to lie within

### hold

```mach
pub fun hold(w: *Walk, p: *Point, h: Held) err[std.allocator.Error]
```

`h` added to what `p` holds, as `holds` adds it

### holds

```mach
pub fun holds(w: *Walk, p: *Point, given: Held) res[bool, std.allocator.Error]
```

`h` added to what `p` holds unless an extent it holds already holds every byte of it, and joined into one it
overlaps or meets of the same register's version or symbol, which together hold exactly the bytes the two did, so a
run of stores holds one extent and not one per store. one an access is known only to lie within is held whole

| Parameter | |
| :--- | :--- |
| **returns** | whether what `p` holds changed |

### gather

```mach
pub fun gather(v: *std.collections.vector.Vector[Held], h: Held) err[std.allocator.Error]
```

`h` added to the extents of `v` whose bytes alone matter, joined into one it meets

### may_alias

```mach
pub fun may_alias(w: *Walk, held: *Held, at: *Held) bool
```

whether `held` and `at` may share a byte: only extents of one version of one register, or off one symbol, both of
known offset and length, are known apart, when they do not overlap, and extents off two symbols or a symbol and its
got slot always are, as are one off a symbol and one in the frame or stated to hold no global's bytes, and one off
the stack pointer's value on entry and one off the aligned origin, both of known offset and length, are where their
spans do not overlap

### inside

```mach
pub fun inside(inner: *Held, outer: *Held) bool
```

whether every byte of `inner` is one of `outer`: both of one version of one register, or off one symbol, and of known
offset and length

### off_unknown

```mach
pub fun off_unknown(h: *Held)
```

`h` known only to lie off its base's value, as a register deciding its offset leaves it, unless it is placed nowhere

### unpublish

```mach
pub fun unpublish(w: *Walk, p: *Point, at: *Held)
```

the extents `p` knows public taken out where a secret stored at `at` may reach them, every one for an address the walk
does not place but a private one

### unpublish_untyped

```mach
pub fun unpublish_untyped(w: *Walk, p: *Point, at: *Held)
```

`unpublish` of a callee's write at `at`, keeping the extents a typed frame extent holds, where no callee's write puts
a secret (`is_typed`)

### is_private

```mach
pub fun is_private(w: *Walk, at: *Held) bool
```

whether every byte of `at` is one of a private extent of `w`, so no access the walk does not place exactly in the
frame reaches it. the bytes may lie across several, as a load of a pair reads two adjacent save slots

### covered

```mach
pub fun covered(at: *Held, of: *std.collections.vector.Vector[Held]) bool
```

whether every byte of `at` is one of an extent of `of`, the bytes possibly across several

### privately_apart

```mach
pub fun privately_apart(w: *Walk, x: *Held, y: *Held) bool
```

whether `x` and `y` are known apart by a private extent: one lies within one and the walk does not place the other
in the frame where it may reach it, so whatever else may alias the two may not

### is_typed

```mach
pub fun is_typed(w: *Walk, p: *Point, at: *Held) bool
```

whether every byte of `at` is one of a typed frame extent of `w` that holds what its statement says under `p`: no
secret at an address the walk does not place is typed by no statement. a secret every statement types secret sits in
storage of a secret type, which no pointer to a typed extent's storage reaches, as `*T` never casts to `*^T`, a
trusted callee's own walk refused a secret stored through a pointer its type states public, and a callee it does not
trust follows the type system, so none reaches the extent

### typed_read

```mach
pub fun typed_read(w: *Walk, p: *Point, at: *Held) bool
```

whether extent `at`, which a callee may read, holds a secret under `p` only in storage a statement types secret
(`typed_held`): in the frame, within locals whose type the producer states, and no byte of it a typed extent holds
holding one, as `at` may span a local's public and secret members

### typed_parts

```mach
pub fun typed_parts(w: *Walk, p: *Point, h: *Held) bool
```

`typed_held` of each part of held extent `h` under `p` a call may reach, where `h` spans several frame objects: every
byte of it kept, private, owned by the walk, or within a stated local and no typed extent

### memory_secret

```mach
pub fun memory_secret(w: *Walk, p: *Point) bool
```

whether memory under `p` may hold a secret a callee may read: at any address, or in a held extent that is neither
private nor storage a statement types secret, which a callee reaches only through its secret type (`typed_held`)

### any_secret

```mach
pub fun any_secret(w: *Walk, p: *Point) bool
```

whether anything a callee may read under `p` may hold a secret: a register, memory (`memory_secret`) or a value of
a typed stream's stack

### keep_private

```mach
pub fun keep_private(w: *Walk, p: *Point)
```

the extents `p` knows public kept only where they are private, as a secret made possible at every address the walk
does not place in the frame leaves them

### everywhere

```mach
pub fun everywhere(p: *Point)
```

a secret made possible at any address in `p`, none spared, at one no statement types secret

### everywhere_typed

```mach
pub fun everywhere_typed(p: *Point)
```

a secret made possible at any address in `p`, none spared, by a store a statement types secret or by a trusted
callee, whose own walk checked its stores so

### rewritten

```mach
pub fun rewritten(p: *Point, k: opt[u64])
```

entry `k` given a new value under `p`, or any entry for none, so nothing is known any longer off the one it held: what
was held off it is at an address the walk does not place, and what was kept or made public off it is known no longer

### narrow

```mach
pub fun narrow(w: *Walk, spared: *std.collections.vector.Vector[Held], by: *std.collections.vector.Vector[Held]) res[bool, std.allocator.Error]
```

the extents `spared` holds narrowed to the bytes `by` holds as well: each of either lying within one of the other,
so what both spare and no more

| Parameter | |
| :--- | :--- |
| **returns** | whether `spared` changed |

### secret_at

```mach
pub fun secret_at(w: *Walk, p: *Point, at: *Held) bool
```

whether the bytes of `at` may hold a secret under `p`. a private extent holds none a secret at any address puts there,
an extent the walk does not place in the frame none a private one holds, a typed one none a secret every statement
types secret puts at an address the walk does not place in the frame (`typed_apart`), a global's bytes no seed states
secret none a secret every statement types secret puts anywhere (`public_global`), and data the program never writes
none but what a seed of its own symbol holds, a symbol's got slot, which the loader alone writes, among them

### secret_global

```mach
pub fun secret_global(w: *Walk, at: *Held) bool
```

whether every byte of `at`, off a symbol, lies in a global a symbol seed states secret, one of no stated length
covering every byte off its symbol

### made_public

```mach
pub fun made_public(p: *Point, at: *Held) bool
```

whether every byte of `at` is of an extent `p` knows public, the bytes possibly across several, as a record's
members each stored on its own

