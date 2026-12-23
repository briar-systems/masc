[masc](../README.md) / [walk](README.md) / **calls**

# masc.walk.calls

calls and jumps out: the model of a callee, and what it takes, publishes and leaves secret

Source: [`src/walk/calls.mach`](../../../src/walk/calls.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`result_secret`](#result_secret) | the bytes of the register of a piece of the function's own results its declaration states public that hold a secret in `p`, where it returns or makes a tail call, `WHOLE` for a row lying within one or bytes of its result returned by reference its declaration states public that may hold one, off the address register's value on entry, none where none does |
| [`named_past`](#named_past) | whether model `c` names a popped value past the `popped` its call pops |
| [`within_extent`](#within_extent) | whether extent `x` lies within extent `y`, off the same base or symbol and entry |
| [`join`](#join) | the join of the call modeled by `c` under `r`, where it starts, popping `popped` values, and whether a secret reaches it through what it does not accept, its kept and written extents placed into `w.kept` and `w.wrote` |
| [`modeled`](#modeled) | the call modeled by `c`, whose own instruction `apply` has applied to `p`, leaving its callee's effects at `version`: a preserved row and a program counter's, the return point, keep what the instruction left and the stack pointer's rows what `w.saved` holds, a written row is secret but the rows of the result pieces its callee's declaration states (`result_rows`), each public where `followed` says they follow arguments holding no secret (`Call.follows`), as nothing states what a callee leaves in a register it may clobber, and a row it states neither is secret when anything is, as with no model, each of the others of the version and of no known offset |
| [`unread`](#unread) | the verdict that the code at offset `at` could not be read, as `message` says |
| [`clear`](#clear) | the place of the declassify point `d` after `ins` made to hold no secret in `p`, the state the instruction leaves: a register row it writes, an entry it writes through an operand holding its id, a value of the `left` it leaves on top of the stack, and an extent one of its touches writes whole, known public until a secret may be stored there |
| [`plant`](#plant) | the place of the written seed `e` at `ins` made to hold a secret in `p`, the state the instruction leaves: a register row it writes, an entry it writes through an operand holding its id, a value of the `left` it leaves on top of the stack, and an extent one of its touches writes whole, each place `clear` takes after it |
| [`lifts`](#lifts) | the declassify points before `ins` at `at` applied to `r`, its places of one pass as `lift` takes them |

---

## Functions

### result_secret

```mach
pub fun result_secret(w: *Walk, p: *Point, popped: usize) res[opt[Leak], std.allocator.Error]
```

the bytes of the register of a piece of the function's own results its declaration states public that hold a secret
in `p`, where it returns or makes a tail call, `WHOLE` for a row lying within one or bytes of its result returned by
reference its declaration states public that may hold one, off the address register's value on entry, none where
none does. a row holding the register and more is no part of
the piece, which a caller takes as clobbered past it (`result_rows`)

### named_past

```mach
pub fun named_past(c: *Call, popped: usize) bool
```

whether model `c` names a popped value past the `popped` its call pops

### within_extent

```mach
pub fun within_extent(x: *Extent, y: *Extent) bool
```

whether extent `x` lies within extent `y`, off the same base or symbol and entry

### join

```mach
pub fun join(w: *Walk, r: *Point, c: *Call, popped: usize) res[Joined, std.allocator.Error]
```

the join of the call modeled by `c` under `r`, where it starts, popping `popped` values, and whether a secret reaches
it through what it does not accept, its kept and written extents placed into `w.kept` and `w.wrote`. a callee whose
reads are stated takes a secret in memory it does not keep and in an entry as secret, so those join it and are
accepted

### modeled

```mach
pub fun modeled(w: *Walk, p: *Point, version: u64, c: *Call, joined: bool, followed: bool) err[std.allocator.Error]
```

the call modeled by `c`, whose own instruction `apply` has applied to `p`, leaving its callee's effects at `version`:
a preserved row and a program counter's, the return point, keep what the instruction left and the stack pointer's
rows what `w.saved` holds, a written row is secret but the rows of the result pieces its callee's declaration states
(`result_rows`), each public where `followed` says they follow arguments holding no secret (`Call.follows`), as
nothing states what a callee leaves in a register it may clobber, and a row it states neither is
secret when anything is, as with no model, each of the others of the version and of no known offset. whether or not a
secret joined it, every byte it does not keep may hold a secret after it, globals included, and every byte it writes
does, but the bytes of a typed frame extent: a callee reaches secret storage through pointers it is handed or reads,
so it may copy a secret into storage of a secret type it was given no secret for, and stores none into bytes whose
type is public, as its own walk refused that where it is trusted and the type system where it is not. a callee it
does not trust given a secret (`joined`) may have written memory it reached while one was there, so after it no
typed extent holds more than any other does, and what it writes where the walk does not place it in the frame may
be a secret at an address no statement types

### unread

```mach
pub fun unread(message: str, at: usize) opt[Verdict]
```

the verdict that the code at offset `at` could not be read, as `message` says

### clear

```mach
pub fun clear(w: *Walk, p: *Point, pre: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, d: *Declassify, left: usize) res[bool, std.allocator.Error]
```

the place of the declassify point `d` after `ins` made to hold no secret in `p`, the state the instruction leaves: a
register row it writes, an entry it writes through an operand holding its id, a value of the `left` it leaves on top
of the stack, and an extent one of its touches writes whole, known public until a secret may be stored there. a frame
slot is placed off its base register under `pre`, the state where the instruction starts

| Parameter | |
| :--- | :--- |
| **returns** | whether the instruction writes the place, false refusing the point |

### plant

```mach
pub fun plant(w: *Walk, p: *Point, pre: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, e: *Written, callee: *Call, left: usize) res[bool, std.allocator.Error]
```

the place of the written seed `e` at `ins` made to hold a secret in `p`, the state the instruction leaves: a register
row it writes, an entry it writes through an operand holding its id, a value of the `left` it leaves on top of the
stack, and an extent one of its touches writes whole, each place `clear` takes after it. a call writes more than its
footprint states, what `callee_writes` and `held_by_call` say, or any entry of a typed stream. `callee` is its model,
nil for none, and a frame slot is placed off its base register under `pre`, the state where the instruction starts

| Parameter | |
| :--- | :--- |
| **returns** | whether the instruction writes the place, false refusing the seed |

### lifts

```mach
pub fun lifts(w: *Walk, r: *Point, at: usize, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, s: *Shape, memory: bool) res[opt[Verdict], std.allocator.Error]
```

the declassify points before `ins` at `at` applied to `r`, its places of one pass as `lift` takes them

| Parameter | |
| :--- | :--- |
| **returns** | none when every one names a place the instruction reads, else the refusal of the first that does not |

