[masc](../README.md) / [walk](README.md) / **points**

# masc.walk.points

the state at one point of the code: its secret rows and entries, joined and compared

Source: [`src/walk/points.mach`](../../../src/walk/points.mach)

| Functions | |
| :--- | :--- |
| [`bit_of`](#bit_of) | whether the bit of register row `row` is set in `words` |
| [`set_bit`](#set_bit) | the bit of register row `row` in `words` set to `on` |
| [`failed`](#failed) | a result that failed with `e` |
| [`key`](#key) | the key of entry `index` of space `space`, in the order the keys of a point's entries keep |
| [`insert_key`](#insert_key) | `k` added to the ascending `keys` unless they hold it |
| [`entry_secret`](#entry_secret) | whether entry `k` may hold a secret under `p` |
| [`set_entry`](#set_entry) | entry `k` made to hold a secret under `p` or none |
| [`any_entry`](#any_entry) | whether some entry may hold a secret under `p` |
| [`is_local`](#is_local) | whether entry `k` is the function's own, so no callee reaches it |
| [`shared_entry`](#shared_entry) | whether an entry a callee reaches may hold a secret under `p` |
| [`point_init`](#point_init) | a point holding nothing, its lists empty |
| [`entry_point_init`](#entry_point_init) | a point of `w`'s file holding nothing secret, every register at its entry version and the operand stack empty |
| [`point_dnit`](#point_dnit) | the lists of point `p` released |
| [`refill`](#refill) | `into` made to hold what `from` holds, its storage reused |
| [`assign`](#assign) | `into` made the same as `from`, its lists' storage reused |
| [`copy`](#copy) | a copy of `from` |
| [`same`](#same) | whether `x` and `y` are the same entry in every member |

---

## Functions

### bit_of

```mach
pub fun bit_of(words: *u64, row: u32) bool
```

whether the bit of register row `row` is set in `words`

### set_bit

```mach
pub fun set_bit(words: *u64, row: u32, on: bool)
```

the bit of register row `row` in `words` set to `on`

### failed

```mach
pub fun failed[T](e: std.allocator.Error) res[T, std.allocator.Error]
```

a result that failed with `e`

### key

```mach
pub fun key(space: u16, index: u32) u64
```

the key of entry `index` of space `space`, in the order the keys of a point's entries keep

### insert_key

```mach
pub fun insert_key(keys: *std.collections.vector.Vector[u64], k: u64) err[std.allocator.Error]
```

`k` added to the ascending `keys` unless they hold it

### entry_secret

```mach
pub fun entry_secret(p: *Point, k: u64) bool
```

whether entry `k` may hold a secret under `p`

### set_entry

```mach
pub fun set_entry(p: *Point, k: u64, secret: bool) err[std.allocator.Error]
```

entry `k` made to hold a secret under `p` or none

### any_entry

```mach
pub fun any_entry(p: *Point) bool
```

whether some entry may hold a secret under `p`

### is_local

```mach
pub fun is_local(w: *Walk, k: u64) bool
```

whether entry `k` is the function's own, so no callee reaches it

### shared_entry

```mach
pub fun shared_entry(w: *Walk, p: *Point) bool
```

whether an entry a callee reaches may hold a secret under `p`

### point_init

```mach
pub fun point_init(a: *std.allocator.Allocator) Point
```

a point holding nothing, its lists empty

### entry_point_init

```mach
pub fun entry_point_init(w: *Walk) res[Point, std.allocator.Error]
```

a point of `w`'s file holding nothing secret, every register at its entry version and the operand stack empty

### point_dnit

```mach
pub fun point_dnit(p: *Point)
```

the lists of point `p` released

### refill

```mach
pub fun refill[T](into: *std.collections.vector.Vector[T], from: *std.collections.vector.Vector[T]) err[std.allocator.Error]
```

`into` made to hold what `from` holds, its storage reused

### assign

```mach
pub fun assign(into: *Point, from: *Point) err[std.allocator.Error]
```

`into` made the same as `from`, its lists' storage reused

### copy

```mach
pub fun copy(w: *Walk, from: *Point) res[Point, std.allocator.Error]
```

a copy of `from`

### same

```mach
pub fun same(x: *Held, y: *Held) bool
```

whether `x` and `y` are the same entry in every member

