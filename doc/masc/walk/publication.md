[masc](../README.md) / [walk](README.md) / **publication**

# masc.walk.publication

what declassification makes public

Source: [`src/walk/publication.mach`](../../../src/walk/publication.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.footprint`](../core/footprint.md), [`masc.core.operand`](../core/operand.md), [`masc.core.register`](../core/register.md).

| Functions | |
| :--- | :--- |
| [`publish`](#publish) | `h` added to the extents `p` knows public unless it knows it |
| [`held_by_touch`](#held_by_touch) | the extent `e` of the memory a declassify point names as the touch of the instruction walked formed from its base register and holding it whole would name it, or off its symbol as a touch the sites place holding it whole names it, a touch that writes for `writes` and else one that reads |
| [`held_by_frame`](#held_by_frame) | the frame slot `e` a declassify point names, off its base register's value under `pre`, the state where the instruction walked starts, when a touch of that instruction holds it whole, one that writes for `writes` and else one that reads, through whichever register |
| [`names_entry`](#names_entry) | whether `ins` reads, for `role` operand.READ, or writes, for operand.WRITE, the entry of key `k` through an operand holding its id |
| [`touched`](#touched) | a successful result saying `ok` |
| [`publish_row`](#publish_row) | register row `row` made public in `p`, and every row a write through it extending as `extend` overwrites, as `register.overwrites` decides: KEEP for the rows lying within it, or what the write a point after it names leaves |
| [`lift`](#lift) | the place of the declassify point `d` before `ins` made public in `r`, the state the instruction's reads are decided under: a register row it reads, an entry it reads through an operand holding its id, a value it pops, and with `memory` set, once `w.touches` holds its touches, an extent one it reads holds whole |

---

## Functions

### publish

```mach
pub fun publish(p: *Point, h: Held) err[std.allocator.Error]
```

`h` added to the extents `p` knows public unless it knows it

### held_by_touch

```mach
pub fun held_by_touch(w: *Walk, e: *Extent, writes: bool) opt[Held]
```

the extent `e` of the memory a declassify point names as the touch of the instruction walked formed from its base
register and holding it whole would name it, or off its symbol as a touch the sites place holding it whole names it,
a touch that writes for `writes` and else one that reads. none when no touch does, or `e` is of no register row or
symbol, of no length, or off a symbol and stated to hold no global's bytes

### held_by_frame

```mach
pub fun held_by_frame(w: *Walk, pre: *Point, e: *Extent, writes: bool) opt[Held]
```

the frame slot `e` a declassify point names, off its base register's value under `pre`, the state where the
instruction walked starts, when a touch of that instruction holds it whole, one that writes for `writes` and else one
that reads, through whichever register. none when no touch does, or `e` is of no register row or of no length

### names_entry

```mach
pub fun names_entry(ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, k: u64, role: masc.core.operand.Role) bool
```

whether `ins` reads, for `role` operand.READ, or writes, for operand.WRITE, the entry of key `k` through an operand
holding its id

### touched

```mach
pub fun touched(ok: bool) res[bool, std.allocator.Error]
```

a successful result saying `ok`

### publish_row

```mach
pub fun publish_row(w: *Walk, p: *Point, row: u32, extend: opt[masc.core.register.Extend]) err[std.allocator.Error]
```

register row `row` made public in `p`, and every row a write through it extending as `extend` overwrites, as
`register.overwrites` decides: KEEP for the rows lying within it, or what the write a point after it names leaves

### lift

```mach
pub fun lift(w: *Walk, r: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, s: *Shape, d: *Declassify, memory: bool) res[bool, std.allocator.Error]
```

the place of the declassify point `d` before `ins` made public in `r`, the state the instruction's reads are decided
under: a register row it reads, an entry it reads through an operand holding its id, a value it pops, and with
`memory` set, once `w.touches` holds its touches, an extent one it reads holds whole. a place of the other pass is
left as it is

| Parameter | |
| :--- | :--- |
| **returns** | whether the instruction reads the place, false refusing the point |

