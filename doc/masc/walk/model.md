[masc](../README.md) / [walk](README.md) / **model**

# masc.walk.model

the state of one walk and the records its parts pass between them

Source: [`src/walk/model.mach`](../../../src/walk/model.mach)

Uses types from [`masc.core.compress`](../core/compress.md), [`masc.core.config`](../core/config.md), [`masc.core.effect`](../core/effect.md), [`masc.core.fixup`](../core/fixup.md), [`masc.core.register`](../core/register.md), [`masc.core.state`](../core/state.md), [`masc.core.stream`](../core/stream.md).

| Type | | |
| :--- | :--- | :--- |
| [`Held`](#held) | `rec` | an extent that may hold a secret |
| [`Formed`](#formed) | `rec` | what a register row holds of a symbol's address, as the sites of the instructions writing it place it |
| [`Forming`](#forming) | `rec` | a register row given a symbol's address or a part of one by the instruction walked |
| [`Frame`](#frame) | `rec` | the value a register holds as an offset from one version of a register's value, the stack pointer's on entry among them, or as a number of its own |
| [`Moved`](#moved) | `rec` | a register given a known value by the instruction walked |
| [`Derived`](#derived) | `rec` | a register the instruction walked writes as a stated function of what it reads, so its secrecy is its inputs' and not all the instruction reads |
| [`Saved`](#saved) | `rec` | a register row as it was where a call starts |
| [`Point`](#point) | `rec` | what is secret where an instruction starts |
| [`Slotted`](#slotted) | `rec` | a register's value the walk carries through a private frame slot: the slot, placed exactly, and the value a store of a register as wide as the stack pointer left there, a number or a register's value on entry, which no instruction makes anew |
| [`Touch`](#touch) | `rec` | a memory access of one instruction, placed as the walk names extents |
| [`Pointing`](#pointing) | `rec` | a pointer seed, with the register its instruction loads the pointer into once the walk has read the instruction |
| [`Pointed`](#pointed) | `rec` | a register value a pointer seed's statement holds for under a state |
| [`Shape`](#shape) | `rec` | what the walk's ordered read of a typed stream found of the instruction starting at one offset |
| [`Clause`](#clause) | `rec` | a catch clause of a catching block |
| [`Block`](#block) | `rec` | a structured block of a typed stream's code |
| [`Walk`](#walk) | `rec` | the walk's storage |
| [`Found`](#found) | `rec` | where `k` is in the ascending `keys`, or where it would go |
| [`Span`](#span) | `rec` | the bytes off the stack pointer's value on entry an extent in the frame of known offset and length may cover: its own off the value on entry, and off the aligned origin every byte it covers wherever in its interval the origin lies |
| [`Moving`](#moving) | `rec` | the one data register an instruction moves whole between itself and a private frame slot through its one memory access, and the slot |
| [`Parts`](#parts) | `rec` | the data register operands of an instruction of one role, read or written whole, none a memory operand's, while each is of one width |
| [`Joined`](#joined) | `rec` | the join of a call and what it accepts |
| [`Leak`](#leak) | `rec` | the bytes of a value that may hold a secret where it may hold none, bit k its k-th, in a value `width` bytes wide, none and 0 where the walk holds the value whole |
| [`Number`](#number) | `rec` | a number a register holds and the register's width |
| [`Lane`](#lane) | `rec` | a register row's place among the bytes the walk holds per byte |
| [`Bank`](#bank) | `rec` | a bank of general registers whose secrecy the walk holds per byte |
| [`Valued`](#valued) | `rec` | a register the instruction walked writes by a relation stating each byte |
| [`Counted`](#counted) | `rec` | how many values an instruction of a typed stream pops and pushes, as the stream resolves its signature's types |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ENTRY` | `u64` | `0` | the version of a register's value on entry |
| `ALIGNED` | `u64` | `0xFFFF_FFFF_FFFF_FFFF` | the version of the stack pointer's row holding the aligned origin (`Aligned`), which no instruction or join makes, as their versions are twice an offset plus 1 or 2 |
| `NO_FILE` | `masc.core.register.File` | `register.File{...}` | the register file of a set that names no register, as a typed stream's |
| `UNFORMED` | `Formed` | `Formed{...}` |  |
| `UNKNOWN` | `Frame` | `Frame{...}` |  |
| `UNPLACED` | `Held` | `Held{...}` | an extent the walk does not place |
| `NO_POINT` | `u32` | `0xFFFF_FFFF` |  |
| `THROUGH` | `u32` | `0xFFFF_FFFE` |  |
| `NO_BLOCK` | `u32` | `0xFFFF_FFFF` |  |
| `NO_OFFSET` | `usize` | `0 - 1` |  |
| `NO_ACCESS` | `u32` | `0xFFFF_FFFF` |  |
| `NO_PARTS` | `Parts` | `Parts{...}` |  |
| `WHOLE` | `Leak` | `Leak{...}` |  |
| `MAX_SPREAD` | `u64` | `256` | the bytes past which an extent is not checked byte by byte |
| `NO_BANK` | `u32` | `0xFFFF_FFFF` |  |
| `MAX_BANKS` | `usize` | `64` |  |
| `CONSTANT_BIT` | `i64` | `-1` | the source of a bit of a register a spread writes that is a constant, or that may be computed from every input |
| `EVERY_BIT` | `i64` | `-2` |  |
| `MOVED` | `masc.core.effect.Spread` | `0xFF` | a spread of no data line, a register read moved whole into the one written |

## Types

### Held

```mach
pub rec Held {
    base:    u32;
    space:   u16;
    version: u64;
    symbol:  u32;
    slot:    bool;
    offset:  i64;
    length:  u64;
    indexed: bool;
    apart:   bool;
    within:  bool;
}
```

an extent that may hold a secret

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `u32` | the register row its address is formed from, the stack pointer's for one of a register of a known offset, the index of the local holding it in code of a typed stream, which has no rows, effect.NO_ROW for an address neither forms |
| `space` | `u16` | of one off a local, its index space |
| `version` | `u64` | the version of that register's value, ENTRY for one of a register of a known offset |
| `symbol` | `u32` | with base effect.NO_ROW, the symbol whose address it is off, operand.NO_SYMBOL for an address the walk does not place |
| `slot` | `bool` | whether it is off the address of the symbol's got slot rather than the symbol's |
| `offset` | `i64` | added to it |
| `length` | `u64` | the bytes it covers, 0 for a length the walk does not know |
| `indexed` | `bool` | whether a register decides its offset, as an index or a stride, so it is known only to lie off its base's value, at an offset and of a length the walk does not know, both 0 |
| `apart` | `bool` | whether it is of an extent stated to hold no global's bytes (`Extent.no_global`), never with a symbol |
| `within` | `bool` | of an access a within seed places, whether it is known only to lie within the extent, not to cover it, which no extent held or known public is |

### Formed

```mach
pub rec Formed {
    piece:     masc.core.fixup.Piece;
    symbol:    u32;
    offset:    i64;
    slot:      bool;
    partnered: bool;
    site:      u64;
}
```

what a register row holds of a symbol's address, as the sites of the instructions writing it place it

| Field | Type | |
| :--- | :--- | :--- |
| `piece` | `masc.core.fixup.Piece` | fixup.WHOLE for the address, fixup.HIGH for its high part a low part completes, fixup.NO_PIECE for none |
| `symbol` | `u32` | the symbol |
| `offset` | `i64` | added to its address |
| `slot` | `bool` | whether it is of the symbol's got slot rather than the symbol |
| `partnered` | `bool` | for a high part, whether a low part completes it only by naming its instruction as its partner, as risc-v's pcrel_hi20, else by naming the same symbol and offset, as aarch64's page |
| `site` | `u64` | for a high part, where the instruction that formed it starts |

### Forming

```mach
pub rec Forming {
    row:    u32;
    formed: Formed;
}
```

a register row given a symbol's address or a part of one by the instruction walked

### Frame

```mach
pub rec Frame {
    known:   bool;
    offset:  i64;
    number:  bool;
    root:    u32;
    version: u64;
}
```

the value a register holds as an offset from one version of a register's value, the stack pointer's on entry among
them, or as a number of its own

| Field | Type | |
| :--- | :--- | :--- |
| `known` | `bool` | whether the walk knows it |
| `offset` | `i64` | the offset, or the number, when it does |
| `number` | `bool` | whether it is the number `offset`, which no register moves, as a large offset risc-v's lui builds |
| `root` | `u32` | the register row the offset is from, when it is not a number |
| `version` | `u64` | the version of that row's value |

### Moved

```mach
pub rec Moved {
    row:   u32;
    frame: Frame;
}
```

a register given a known value by the instruction walked

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row |
| `frame` | `Frame` | the value |

### Derived

```mach
pub rec Derived {
    row:    u32;
    secret: bool;
}
```

a register the instruction walked writes as a stated function of what it reads, so its secrecy is its inputs' and
not all the instruction reads

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row |
| `secret` | `bool` | whether any input of its value may hold a secret |

### Saved

```mach
pub rec Saved {
    row:     u32;
    taint:   bool;
    version: u64;
    frame:   Frame;
}
```

a register row as it was where a call starts

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row |
| `taint` | `bool` | whether it may hold a secret |
| `version` | `u64` | its version |
| `frame` | `Frame` | its offset from the stack pointer's value on entry |

### Point

```mach
pub rec Point {
    taint:    std.collections.vector.Vector[u64];
    versions: std.collections.vector.Vector[u64];
    frames:   std.collections.vector.Vector[Frame];
    formed:   std.collections.vector.Vector[Formed];
    held:     std.collections.vector.Vector[Held];
    public:   std.collections.vector.Vector[Held];
    anywhere: bool;
    untyped:  bool;
    spared:   std.collections.vector.Vector[Held];
    config:   opt[masc.core.config.State];
    stack:    std.collections.vector.Vector[bool];
    entries:  std.collections.vector.Vector[u64];
    except:   bool;
    pointed:  std.collections.vector.Vector[Pointed];
    rebound:  std.collections.vector.Vector[Held];
    unbound:  bool;
    written:  std.collections.vector.Vector[Held];
    slotted:  std.collections.vector.Vector[Slotted];
    bytes:    std.collections.vector.Vector[u8];
}
```

what is secret where an instruction starts

| Field | Type | |
| :--- | :--- | :--- |
| `taint` | `std.collections.vector.Vector[u64]` | the register rows that may hold a secret in some bit, one bit per row, every row overlapping one that does included |
| `versions` | `std.collections.vector.Vector[u64]` | the version of each register row's value |
| `frames` | `std.collections.vector.Vector[Frame]` | the offset of each register row's value from the stack pointer's on entry |
| `formed` | `std.collections.vector.Vector[Formed]` | what each register row's value holds of a symbol's address |
| `held` | `std.collections.vector.Vector[Held]` | the extents that may hold a secret, no two of one register's version or one symbol overlapping or meeting where `joins` would make them one |
| `public` | `std.collections.vector.Vector[Held]` | the extents a declassify point after an instruction made public, or a store of no secret placed exactly in the frame, which hold no secret whatever `held` and `anywhere` say until a secret may be stored there |
| `anywhere` | `bool` | whether a secret may be at any address but those `spared` holds |
| `untyped` | `bool` | with `anywhere`, whether that secret may be at an address no statement types secret, so a callee whose reads are not stated may reach it through storage its type calls public: not where every store of a secret the walk does not place was stated secret, as each of machine code is, or a trusted callee's, checked so |
| `spared` | `std.collections.vector.Vector[Held]` | the extents a call model kept, which hold what `held` and `public` say even when `anywhere` is set, empty unless it is |
| `config` | `opt[masc.core.config.State]` | the configuration state in force, none when not known |
| `stack` | `std.collections.vector.Vector[bool]` | a typed stream's operand stack, the bottom first, whether each value may hold a secret |
| `entries` | `std.collections.vector.Vector[u64]` | the keys of the index space entries that may hold a secret, by `key`, ascending, or with `except` the entries known to hold none |
| `except` | `bool` | whether every entry `entries` does not name may hold a secret, as after a call |
| `pointed` | `std.collections.vector.Vector[Pointed]` | the register values a pointer seed's statement holds for, each loaded from a slot no inline block's store may have rewritten, or moved from one such by a relation (`carry_pointers`) |
| `rebound` | `std.collections.vector.Vector[Held]` | the frame extents an inline block's store wrote, whose pointer no longer holds what a binding states of it |
| `unbound` | `bool` | whether an inline block's store the walk does not place in the frame, or a call writing memory, may have rewritten any frame slot that is not private |
| `written` | `std.collections.vector.Vector[Held]` | the frame extents a store of the function's own placed exactly there wrote, whatever it stored, which no store it does not place unwrites |
| `slotted` | `std.collections.vector.Vector[Slotted]` | the private frame slots holding a register's value a store left there, which a load of the slot gives back |
| `bytes` | `std.collections.vector.Vector[u8]` | of each bank of general registers the walk holds per byte (`Walk.banks`), the bytes that may hold a secret, bit k its k-th byte from its least significant. a row's bit in `taint` is set exactly where one of its bytes here is, and a tainted row none of whose bytes is set holds a secret in every byte |

### Slotted

```mach
pub rec Slotted {
    at:    Held;
    frame: Frame;
}
```

a register's value the walk carries through a private frame slot: the slot, placed exactly, and the value a store of a
register as wide as the stack pointer left there, a number or a register's value on entry, which no instruction makes
anew. a private slot is reached only by accesses the walk places exactly in the frame, so every write that could
change what it holds is one the walk sees, and a load of it gives the register the value stored

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Held` | the slot |
| `frame` | `Frame` | the value |

### Touch

```mach
pub rec Touch {
    reads:   bool;
    writes:  bool;
    keeps:   bool;
    operand: u8;
    at:      Held;
    row:     u32;
    rebased: i64;
    named:   u8;
    index:   u32;
    seeded:  bool;
    secret:  bool;
    ranged:  bool;
}
```

a memory access of one instruction, placed as the walk names extents

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `bool` | whether it reads |
| `writes` | `bool` | whether it writes |
| `keeps` | `bool` | whether a write may leave any of its bytes as they were (`operand.KEEP`), so it may add secrecy and never removes it, counts no byte as written and holds no value a later load takes |
| `operand` | `u8` | the memory operand whose access it is, field.NO_OPERAND for one an effect states through a pointer or none |
| `at` | `Held` | the extent it touches |
| `row` | `u32` | the register row its address is formed from, effect.NO_ROW for none |
| `rebased` | `i64` | what naming it off the stack pointer added to its offset from that row's value, 0 when it is not |
| `named` | `u8` | the operand an access seed names it by: the one its footprint states it through, or its memory operand, field.NO_OPERAND for none |
| `index` | `u32` | its position in the footprint's accesses, NO_ACCESS for a memory operand the footprint states none of |
| `seeded` | `bool` | whether an access seed states what it reads, which the walk takes for one it does not place |
| `secret` | `bool` | with `seeded`, whether what it reads may hold a secret |
| `ranged` | `bool` | whether a within seed places it, so a store's loop writes every byte of its range before it leaves |

### Pointing

```mach
pub rec Pointing {
    at:     u64;
    row:    u32;
    secret: bool;
}
```

a pointer seed, with the register its instruction loads the pointer into once the walk has read the instruction

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `row` | `u32` | the register row it writes the pointer into, effect.NO_ROW until the walk reads it, or where it writes other than one register from one access |
| `secret` | `bool` | whether what the pointer reaches holds a secret |

### Pointed

```mach
pub rec Pointed {
    row:     u32;
    version: u64;
    secret:  bool;
}
```

a register value a pointer seed's statement holds for under a state

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the register row |
| `version` | `u64` | the version of its value the statement is of |
| `secret` | `bool` | whether what the pointer reaches holds a secret |

### Shape

```mach
pub rec Shape {
    len:     usize;
    counts:  u32;
    targets: u32;
    depths:  u32;
    block:   u32;
    catcher: u32;
    stuck:   bool;
}
```

what the walk's ordered read of a typed stream found of the instruction starting at one offset

| Field | Type | |
| :--- | :--- | :--- |
| `len` | `usize` | its bytes |
| `counts` | `u32` | where in `Walk.counts` the counts of its signature's types start, its pops' then its pushes', each how many values the type stands for, 0 for the polymorphic stack |
| `targets` | `u32` | where in `Walk.targets` the blocks its depths name start |
| `depths` | `u32` | how many |
| `block` | `u32` | the block it opens, splits or closes, NO_BLOCK for none |
| `catcher` | `u32` | the innermost catching block open around it, NO_BLOCK for none |
| `stuck` | `bool` | whether it pushes the polymorphic stack, so control does not go on past it |

### Clause

```mach
pub rec Clause {
    block:  u32;
    values: u32;
}
```

a catch clause of a catching block

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `u32` | the block whose label it takes control to |
| `values` | `u32` | how many values it leaves on that label's stack |

### Block

```mach
pub rec Block {
    open:    usize;
    body:    usize;
    split:   usize;
    close:   usize;
    base:    u32;
    params:  u32;
    results: u32;
    loops:   bool;
    catcher: u32;
    outer:   u32;
    clauses: u32;
    catches: u32;
    every:   bool;
}
```

a structured block of a typed stream's code

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `usize` | where the instruction opening it starts, NO_OFFSET for the function's body |
| `body` | `usize` | where its first instruction starts |
| `split` | `usize` | where the instruction splitting it into two arms starts, NO_OFFSET for none |
| `close` | `usize` | where the instruction closing it starts, NO_OFFSET while it is open |
| `base` | `u32` | the height of the operand stack below its params |
| `params` | `u32` | how many values pass into it |
| `results` | `u32` | how many values it leaves |
| `loops` | `bool` | whether its label is its start, else its close |
| `catcher` | `u32` | the innermost catching block open around what its body holds, itself when it catches, NO_BLOCK for none |
| `outer` | `u32` | the innermost catching block open around it, NO_BLOCK for none |
| `clauses` | `u32` | where in `Walk.clauses` its catch clauses start |
| `catches` | `u32` | how many |
| `every` | `bool` | whether one of them takes every throw, so nothing its body raises goes further out |

### Walk

```mach
pub rec Walk {
    a:        *std.allocator.Allocator;
    code:     *Code;
    timed:    bool;
    ctx:      *masc.core.state.Context;
    timing:   *masc.core.state.Context;
    file:     *masc.core.register.File;
    words:    usize;
    stream:   *masc.core.stream.Hooks;
    locals:   std.collections.vector.Vector[u64];
    points:   std.collections.vector.Vector[u32];
    states:   std.collections.vector.Vector[Point];
    queued:   std.collections.vector.Vector[u64];
    low:      usize;
    heads:    std.collections.vector.Vector[u32];
    fell:     std.collections.vector.Vector[usize];
    missed:   std.collections.vector.Vector[usize];
    idle:     std.collections.vector.Vector[u64];
    next:     usize;
    pre:      Point;
    named:    std.collections.vector.Vector[u64];
    touches:  std.collections.vector.Vector[Touch];
    shaped:   std.collections.vector.Vector[u32];
    shapes:   std.collections.vector.Vector[Shape];
    counts:   std.collections.vector.Vector[u32];
    targets:  std.collections.vector.Vector[u32];
    blocks:   std.collections.vector.Vector[Block];
    clauses:  std.collections.vector.Vector[Clause];
    carried:  std.collections.vector.Vector[bool];
    popped:   std.collections.vector.Vector[bool];
    public:   *Declassified;
    declared: std.collections.vector.Vector[u32];
    chain:    std.collections.vector.Vector[u32];
    overlaps: masc.core.register.Overlaps;
    stack:    u32;
    moved:    std.collections.vector.Vector[Moved];
    derived:  std.collections.vector.Vector[Derived];
    secrets:  *Secrets;
    results:  *Results;
    sown:     std.collections.vector.Vector[u32];
    sowing:   std.collections.vector.Vector[u32];
    stated:   std.collections.vector.Vector[u32];
    after:    std.collections.vector.Vector[u32];
    private:  std.collections.vector.Vector[Held];
    objects:  std.collections.vector.Vector[Held];
    typed:    std.collections.vector.Vector[Held];
    laid:     std.collections.vector.Vector[Held];
    calls:    *Calls;
    called:   std.collections.vector.Vector[u32];
    keeping:  std.collections.vector.Vector[u64];
    writing:  std.collections.vector.Vector[u64];
    kept:     std.collections.vector.Vector[Held];
    owned:    std.collections.vector.Vector[Held];
    accepted: std.collections.vector.Vector[Held];
    wrote:    std.collections.vector.Vector[Held];
    returned: std.collections.vector.Vector[Held];
    yielded:  std.collections.vector.Vector[Held];
    saved:    std.collections.vector.Vector[Saved];
    arch:     *mink.catalog.arch.Arch;
    sited:    std.collections.vector.Vector[u32];
    forming:  std.collections.vector.Vector[Forming];
    state:    Point;
    lifted:   Point;
    expanded: masc.core.compress.Expansions;
    written:  [operand.MAX_OPERANDS]u8;
    at:       usize;
    pointing: std.collections.vector.Vector[Pointing];
    fixing:   std.collections.vector.Vector[u64];
    moding:   std.collections.vector.Vector[u64];
    switches: std.collections.vector.Vector[u64];
    inlined:  std.collections.vector.Vector[u64];
    saves:    std.collections.vector.Vector[Held];
    stating:  std.collections.vector.Vector[Pointed];
    lanes:    std.collections.vector.Vector[Lane];
    banks:    std.collections.vector.Vector[Bank];
    members:  std.collections.vector.Vector[u32];
    valued:   std.collections.vector.Vector[Valued];
    storing:  opt[u64];
    aligned:  opt[Aligned];
    framing:  opt[u64];
}
```

the walk's storage

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every list of the walk's storage is drawn from |
| `code` | `*Code` | the code walked |
| `timed` | `bool` | whether each row's latency is asked, false for a set whose timing is not guaranteed |
| `ctx` | `*masc.core.state.Context` | the context it runs under, which decodes, takes footprints and picks the stack row and architecture |
| `timing` | `*masc.core.state.Context` | the context a row's timing is classified under, ctx itself where the caller assumes no timing promise |
| `file` | `*masc.core.register.File` | the set's register file, NO_FILE for a set that names no register |
| `words` | `usize` | the words a set over the file's rows spans |
| `stream` | `*masc.core.stream.Hooks` | the set's typed stream hooks, nil for a machine set |
| `locals` | `std.collections.vector.Vector[u64]` | the keys of the entries the function holds of the spaces the hooks state as a function's own, ascending |
| `points` | `std.collections.vector.Vector[u32]` | the state at each instruction start reached, by index into `states`, NO_POINT for none, THROUGH for one a run falls into, which holds no state of its own |
| `states` | `std.collections.vector.Vector[Point]` | the states |
| `queued` | `std.collections.vector.Vector[u64]` | the instruction starts whose state changed and are not walked since, one bit per offset |
| `low` | `usize` | no offset below it is queued |
| `heads` | `std.collections.vector.Vector[u32]` | the instruction start of the run each one THROUGH holds was last walked in |
| `fell` | `std.collections.vector.Vector[usize]` | the instruction each one THROUGH holds was last fallen into from |
| `missed` | `std.collections.vector.Vector[usize]` | where the sides decided jumps did not take start, which another path may reach still |
| `idle` | `std.collections.vector.Vector[u64]` | the instruction starts no path reaches that such a side leads to, one bit per offset, made once the walk is at its fixed point |
| `next` | `usize` | the instruction the instruction walked falls into within its run, NO_OFFSET for none |
| `pre` | `Point` | the state where the instruction walked starts, filled only where a seed or declassify point after it reads it |
| `named` | `std.collections.vector.Vector[u64]` | the rows the operands of the instruction walked name, one bit per row |
| `touches` | `std.collections.vector.Vector[Touch]` | the memory accesses of the instruction walked |
| `shaped` | `std.collections.vector.Vector[u32]` | what the ordered read found of each instruction start of a typed stream, by index into `shapes`, NO_POINT for none |
| `shapes` | `std.collections.vector.Vector[Shape]` | what it found |
| `counts` | `std.collections.vector.Vector[u32]` | the counts of the shapes' signatures |
| `targets` | `std.collections.vector.Vector[u32]` | the blocks the shapes' depths name, by index into `blocks` |
| `blocks` | `std.collections.vector.Vector[Block]` | the blocks of a typed stream's code, the function's body first |
| `clauses` | `std.collections.vector.Vector[Clause]` | the catch clauses of its catching blocks |
| `carried` | `std.collections.vector.Vector[bool]` | the values a branch of the instruction walked carries to its label, the deepest first |
| `popped` | `std.collections.vector.Vector[bool]` | the values the instruction walked pops, the deepest first |
| `public` | `*Declassified` | the caller's declassify points |
| `declared` | `std.collections.vector.Vector[u32]` | the first declassify point at each offset, by index into `public`, NO_POINT for none |
| `chain` | `std.collections.vector.Vector[u32]` | the next declassify point at the offset of each, NO_POINT for none |
| `overlaps` | `masc.core.register.Overlaps` | the rows each row of the file shares storage with |
| `stack` | `u32` | the stack pointer's row, effect.NO_ROW for a set whose code has no call frames |
| `moved` | `std.collections.vector.Vector[Moved]` | the registers the instruction walked gives a known offset |
| `derived` | `std.collections.vector.Vector[Derived]` | the registers it writes as a stated function of what it reads, with their inputs' secrecy |
| `secrets` | `*Secrets` | the caller's seeds |
| `results` | `*Results` | the result pieces the function's declaration states, which every return and tail call leaves as stated, a tail call through a model by its callee's results |
| `sown` | `std.collections.vector.Vector[u32]` | the first frame seed at each offset, by index into `secrets`, NO_POINT for none |
| `sowing` | `std.collections.vector.Vector[u32]` | the next seed of its kind, frame, access or written, at the offset of each seed, NO_POINT for none |
| `stated` | `std.collections.vector.Vector[u32]` | the first access seed at each offset, by index into `secrets`, NO_POINT for none |
| `after` | `std.collections.vector.Vector[u32]` | the first written seed at each offset, by index into `secrets`, NO_POINT for none |
| `private` | `std.collections.vector.Vector[Held]` | the private extents the seeds state, off the stack pointer's value on entry, those that overlap or meet joined into one, as only which bytes they cover is asked |
| `objects` | `std.collections.vector.Vector[Held]` | the frame locals the seeds state, each as stated |
| `typed` | `std.collections.vector.Vector[Held]` | the frame bytes the typed seeds state their locals' types lay out as public, held as the private extents are |
| `laid` | `std.collections.vector.Vector[Held]` | the frame locals whose type the producer states, each byte of them no typed extent holds being of a secret type |
| `calls` | `*Calls` | the caller's call models |
| `called` | `std.collections.vector.Vector[u32]` | the call model at each offset, by index into `calls`, NO_POINT for none |
| `keeping` | `std.collections.vector.Vector[u64]` | the rows the call model of the instruction walked preserves, one bit per row |
| `writing` | `std.collections.vector.Vector[u64]` | the rows it writes, one bit per row |
| `kept` | `std.collections.vector.Vector[Held]` | the extents it keeps, placed where the call starts |
| `owned` | `std.collections.vector.Vector[Held]` | the extents it takes as its own frame, placed where the call starts |
| `accepted` | `std.collections.vector.Vector[Held]` | the extents the call model of the instruction walked accepts a secret in, placed where the call starts |
| `wrote` | `std.collections.vector.Vector[Held]` | the extents it writes, placed there |
| `returned` | `std.collections.vector.Vector[Held]` | of a call's result returned by reference, the bytes its declaration states public that held no secret where the call starts, placed there, which it leaves so |
| `yielded` | `std.collections.vector.Vector[Held]` | of a call whose callee's results follow its arguments, the memory it leaves its result in, placed where the call starts |
| `saved` | `std.collections.vector.Vector[Saved]` | the stack pointer's rows as they were where the call starts |
| `arch` | `*mink.catalog.arch.Arch` | the architecture the context enters, whose bindings a site's relocation kind is read under, nil for none |
| `sited` | `std.collections.vector.Vector[u32]` | the first site at each offset, by index into `code.sites`, NO_POINT for none |
| `forming` | `std.collections.vector.Vector[Forming]` | the registers the instruction walked gives a symbol's address or a part of one |
| `state` | `Point` | the state of the run walked, taken from the point at its head and changed in place by each instruction of it |
| `lifted` | `Point` | a copy of `state` the declassify points before the instruction walked make their places public in, which its reads are decided under |
| `expanded` | `masc.core.compress.Expansions` | the set's compressions indexed by shorter row, which a compressed instruction is read as written through |
| `written` | `[operand.MAX_OPERANDS]u8` | per operand of the instruction walked as it was written, before compression, the operand of the row decoded it takes its value through, field.NO_OPERAND for none, by which a seed's or a site's operand is read |
| `at` | `usize` | where the instruction walked starts |
| `pointing` | `std.collections.vector.Vector[Pointing]` | the pointer seeds |
| `fixing` | `std.collections.vector.Vector[u64]` | the rows of registers the seeds state no instruction may leave a secret in, one bit per row |
| `moding` | `std.collections.vector.Vector[u64]` | the rows of registers a state value the walk reads under is held in, one bit per row |
| `switches` | `std.collections.vector.Vector[u64]` | where the code's own switches of the timing mode start |
| `inlined` | `std.collections.vector.Vector[u64]` | where the instructions of inline blocks start |
| `saves` | `std.collections.vector.Vector[Held]` | the frame extents the seeds state only the frame code writes, off the stack pointer's value on entry |
| `stating` | `std.collections.vector.Vector[Pointed]` | the pointer statements the instruction walked makes of the registers it writes, taken under the state where it starts |
| `lanes` | `std.collections.vector.Vector[Lane]` | each register row's place among the banks held per byte |
| `banks` | `std.collections.vector.Vector[Bank]` | the banks of general registers whose secrecy the walk holds per byte, at most MAX_BANKS |
| `members` | `std.collections.vector.Vector[u32]` | the rows of each bank, laid end to end |
| `valued` | `std.collections.vector.Vector[Valued]` | the registers the instruction walked writes by a relation stating each byte, with the bytes that may hold a secret, taken under the state where it starts |
| `storing` | `opt[u64]` | the bytes of the register the instruction walked stores by a relation stating each byte that may hold a secret, none where no relation states its store |
| `aligned` | `opt[Aligned]` | the aligned origin the seeds state, none where the frame does not realign |
| `framing` | `opt[u64]` | in code of a typed stream, the key of the entry the frame statements name as holding the frame's base (`Origin.base`), none for none |

### Found

```mach
pub rec Found {
    held: bool;
    at:   usize;
}
```

where `k` is in the ascending `keys`, or where it would go

| Field | Type | |
| :--- | :--- | :--- |
| `held` | `bool` | whether it is there |
| `at` | `usize` | its position, or the position it would take |

### Span

```mach
pub rec Span {
    low:  i64;
    high: i64;
}
```

the bytes off the stack pointer's value on entry an extent in the frame of known offset and length may cover: its own
off the value on entry, and off the aligned origin every byte it covers wherever in its interval the origin lies

### Moving

```mach
pub rec Moving {
    row: u32;
    at:  Held;
}
```

the one data register an instruction moves whole between itself and a private frame slot through its one memory
access, and the slot

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the register's row, as wide as the stack pointer |
| `at` | `Held` | the slot, placed exactly, of the register's width |

### Parts

```mach
pub rec Parts {
    count:  u32;
    bytes:  u64;
    rows:   [16]u32;
    secret: [16]bool;
}
```

the data register operands of an instruction of one role, read or written whole, none a memory operand's, while
each is of one width

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | how many, 0 where two differ in width or one is not a plain register of a row |
| `bytes` | `u64` | the width of each |
| `rows` | `[16]u32` | the register row of each |
| `secret` | `[16]bool` | whether each read may hold a secret under the point before the instruction |

### Joined

```mach
pub rec Joined {
    secret:     bool;
    unaccepted: bool;
    leak:       Leak;
    pointed:    bool;
    argued:     bool;
}
```

the join of a call and what it accepts

| Field | Type | |
| :--- | :--- | :--- |
| `secret` | `bool` | whether an argument register, a value it pops, an extent it reads, or any memory it does not keep or entry a callee reaches may hold a secret |
| `unaccepted` | `bool` | whether one of those the model does not state the callee accepts a secret in may: an argument register, value it pops or read extent it does not accept, or, unless its reads are stated, memory it does not keep that no accepted read holds whole, an address no statement types secret (`Point.untyped`) or an entry a callee reaches |
| `leak` | `Leak` | the bytes of the first argument register the walk holds byte by byte that hold a secret where the model accepts none, `WHOLE` where none does |
| `pointed` | `bool` | whether a pointer the callee's declaration states public points into a frame local that may hold a secret |
| `argued` | `bool` | whether an argument register, a value it pops or memory holding an argument of a callee whose results follow its arguments may hold a secret |

### Leak

```mach
pub rec Leak {
    bytes: u64;
    width: u8;
}
```

the bytes of a value that may hold a secret where it may hold none, bit k its k-th, in a value `width` bytes wide,
none and 0 where the walk holds the value whole

### Number

```mach
pub rec Number {
    value: i64;
    bits:  u64;
}
```

a number a register holds and the register's width

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `i64` | the number, sign-extended from the width |
| `bits` | `u64` | the width, at most 64 |

### Lane

```mach
pub rec Lane {
    bank:  u32;
    at:    u8;
    width: u8;
}
```

a register row's place among the bytes the walk holds per byte

| Field | Type | |
| :--- | :--- | :--- |
| `bank` | `u32` | the bank of general registers it is part of, by index into `Walk.banks`, NO_BANK for a row the walk holds whole |
| `at` | `u8` | its first byte within the bank, from the bank's least significant |
| `width` | `u8` | the bytes it covers |

### Bank

```mach
pub rec Bank {
    top:   u32;
    first: u32;
    count: u32;
}
```

a bank of general registers whose secrecy the walk holds per byte

| Field | Type | |
| :--- | :--- | :--- |
| `top` | `u32` | the row covering every byte of it, which a write killing it overwrites whole |
| `first` | `u32` | where its rows start in `Walk.members`, the top first |
| `count` | `u32` | how many |

### Valued

```mach
pub rec Valued {
    row:   u32;
    bytes: u64;
}
```

a register the instruction walked writes by a relation stating each byte

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row |
| `bytes` | `u64` | its bytes that may hold a secret, bit k its k-th from its least significant |

### Counted

```mach
pub rec Counted {
    pops:   u32;
    pushes: u32;
}
```

how many values an instruction of a typed stream pops and pushes, as the stream resolves its signature's types

| Field | Type | |
| :--- | :--- | :--- |
| `pops` | `u32` | the values it pops |
| `pushes` | `u32` | the values it pushes |

