[masc](../README.md) / [walk](README.md) / **edges**

# masc.walk.edges

the successors of each instruction walked, and where the code is left

Source: [`src/walk/edges.mach`](../../../src/walk/edges.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.ct`](../core/ct.md), [`masc.core.effect`](../core/effect.md), [`masc.core.footprint`](../core/footprint.md), [`masc.core.operand`](../core/operand.md), [`masc.core.requirement`](../core/requirement.md).

| Functions | |
| :--- | :--- |
| [`refused`](#refused) | the verdict that the instruction at offset `at` breaks the rule `r` names |
| [`successors`](#successors) | the instruction starts control reaches from `ins` at `at`, each reached with `p`: a typed stream's branch to the blocks its depths name or where the block it opens or splits goes on, a jump to its relative target, as its field holds it, the distance the builder laid out also for one it left to the linker to relax, but a tail call, `tail`, or a machine set's jump past the code's ends, which leave the function, the labels a catch takes what raises to, the values it leaves secret where `secret`, and the next instruction unless it jumps, returns or faults unconditionally or leaves the stack polymorphic |
| [`idle`](#idle) | mark in `w.idle` each instruction start no path reaches that a side a decided jump did not take leads to, read with no state: every way of each jump there, as nothing decides one |
| [`led`](#led) | whether offset `at` starts an instruction a path reaches or a side a decided jump did not take leads to (`idle`) |
| [`leaves`](#leaves) | whether control may leave the function at `ins` at `at`, of control `c`, from `p` other than by a return: a jump that is a tail call, `tail`, or goes past either end of the code, conditional or not, or a machine set's last instruction where it runs on into what follows |

---

## Functions

### refused

```mach
pub fun refused(r: masc.core.ct.Refusal, at: usize) opt[Verdict]
```

the verdict that the instruction at offset `at` breaks the rule `r` names

### successors

```mach
pub fun successors(w: *Walk, p: *Point, at: usize, ins: *masc.codec.Decoded, c: *masc.core.effect.Control, s: *Shape, tail: bool, secret: bool) res[opt[Verdict], std.allocator.Error]
```

the instruction starts control reaches from `ins` at `at`, each reached with `p`: a typed stream's branch to the
blocks its depths name or where the block it opens or splits goes on, a jump to its relative target, as its field
holds it, the distance the builder laid out also for one it left to the linker to relax, but a tail call, `tail`, or
a machine set's jump past the code's ends, which leave the function, the labels a catch takes what raises to, the
values it leaves secret where `secret`, and the next instruction unless it jumps, returns or faults unconditionally
or leaves the stack polymorphic. a conditional jump the walk decides (`decided`) goes only the way it goes

| Parameter | |
| :--- | :--- |
| **returns** | none when every one is in the code, else why the walk cannot follow it |

### idle

```mach
pub fun idle(w: *Walk, store: *std.collections.vector.Vector[masc.core.operand.Value], alts: *std.collections.vector.Vector[masc.core.requirement.Alternative], fp: *masc.core.footprint.Footprint) err[std.allocator.Error]
```

mark in `w.idle` each instruction start no path reaches that a side a decided jump did not take leads to, read with
no state: every way of each jump there, as nothing decides one. what an instruction there does never happens, so a
point, model or seed at its start holds over no execution. code that does not decode leads no further

### led

```mach
pub fun led(w: *Walk, at: usize) bool
```

whether offset `at` starts an instruction a path reaches or a side a decided jump did not take leads to (`idle`)

### leaves

```mach
pub fun leaves(w: *Walk, p: *Point, at: usize, ins: *masc.codec.Decoded, c: *masc.core.effect.Control, tail: bool) bool
```

whether control may leave the function at `ins` at `at`, of control `c`, from `p` other than by a return: a jump
that is a tail call, `tail`, or goes past either end of the code, conditional or not, or a machine set's last
instruction where it runs on into what follows. a jump the walk decides goes only the way it goes, and a call that
ends the code is taken never to return, as a compiler places only one that does not

