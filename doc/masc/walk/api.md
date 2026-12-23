[masc](../README.md) / [walk](README.md) / **api**

# masc.walk.api

what a caller of the walk states and what the walk answers

Source: [`src/walk/api.mach`](../../../src/walk/api.mach)

Uses types from [`masc.core.ct`](../core/ct.md), [`masc.core.operand`](../core/operand.md), [`masc.core.register`](../core/register.md), [`masc.core.set`](../core/set.md).

| Type | | |
| :--- | :--- | :--- |
| [`Extent`](#extent) | `rec` | a memory extent from a register's value or a symbol's address plus an offset |
| [`Global`](#global) | `rec` | the bytes of a global, off a symbol's address |
| [`Entry`](#entry) | `rec` | an entry of one of a typed stream's index spaces, as a wasm function's param is a local |
| [`Slot`](#slot) | `rec` | a frame slot: an extent off the value its base register holds where an instruction starts, as a spill slot off sp or fp once the prologue has moved them, or off the aligned origin |
| [`Origin`](#origin) | `tag` | which value a frame statement's offset is added to |
| [`Aligned`](#aligned) | `rec` | the producer's statement that the frame realigns the stack pointer: the value the stack pointer holds at `offset` from its value on entry, rounded down to a multiple of `align`, the aligned origin |
| [`Seed`](#seed) | `tag` | where a secret is when the code starts, or for a frame slot from where its instruction starts, or from where an instruction leaves one, or whether one is in what an access reads |
| [`Piece`](#piece) | `rec` | the bytes of a register's value that may hold a secret, as a statement of a piece of an argument or a result names them |
| [`Pieces`](#pieces) | `rec` | pieces as a pointer to the caller's rows and a count |
| [`Pointer`](#pointer) | `rec` | the producer's statement that an instruction loads a pointer of a type that states its pointee's secrecy, as an inline block's `mov rax, {s}` loads the value of a `*^u64` local |
| [`Within`](#within) | `rec` | the producer's statement that every byte one memory access of an instruction reaches lies within a range of the function's own frame, as each access of a loop a copy or fill of a frame slot was made into reaches the range the copy or fill moved, which the walk cannot place from the address an index moves |
| [`Private`](#private) | `rec` | the producer's statement that bytes of the function's own frame are private: its own slot whose address never escapes, so a pointer from outside the function, a callee or memory the walk does not place never reaches it |
| [`Local`](#local) | `rec` | the producer's statement of a frame local whose address escapes: its own slot, one object, named off the stack pointer's value on entry as the walk names every frame slot, or in code of a typed stream off its frame base |
| [`Accessor`](#accessor) | `tag` | which memory access of an instruction an access seed names |
| [`Access`](#access) | `rec` | the producer's statement of what one memory access of an instruction reads, as its secrecy types state a load through a pointer |
| [`Written`](#written) | `rec` | the producer's statement that an instruction leaves a secret, whatever it reads, as a call of a callee given nothing secret returns one, or a load the walk places reads one no extent holds |
| [`Secrets`](#secrets) | `rec` | seeds as a pointer to the caller's rows and a count |
| [`Place`](#place) | `tag` | what a declassify point makes public |
| [`Side`](#side) | `tag` | which side of its instruction a declassify point is on |
| [`Declassify`](#declassify) | `rec` | where a value becomes public: a declassify point, which removes the secret from one value at one place and never makes a row's timing independent of its inputs |
| [`Declassified`](#declassified) | `rec` | declassify points as a pointer to the caller's rows and a count, in any order, more than one at an offset allowed |
| [`Registers`](#registers) | `rec` | registers as a pointer to the caller's ids and a count |
| [`Extents`](#extents) | `rec` | extents as a pointer to the caller's rows and a count, each off the value its base register or local holds where the call starts, as a frame slot off sp or fp, or off no register for an address |
| [`Call`](#call) | `rec` | what the caller states of the callee of one call site, a trusted claim the walk reads in place of the callee it does not see |
| [`Result`](#result) | `rec` | a piece of a result a function's declaration states, left in a register at its return |
| [`Results`](#results) | `rec` | result pieces as a pointer to the caller's rows and a count, and the bytes of a result returned by reference the declaration states public |
| [`Calls`](#calls) | `rec` | call models as a pointer to the caller's rows and a count, in any order, one at an offset |
| [`Site`](#site) | `rec` | a symbolic operand of the code the caller encoded, the fixup its builder left there, which the walk places a symbol's address by |
| [`Sites`](#sites) | `rec` | sites as a pointer to the caller's rows and a count, in ascending order of offset |
| [`Code`](#code) | `rec` | encoded code of one function, the bytes the caller encoded |
| [`Finding`](#finding) | `rec` | a secret the walk found where constant-time code may hold none |
| [`Unread`](#unread) | `rec` | code the walk could not follow |
| [`Verdict`](#verdict) | `tag` | what the walk finds of a function |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_PIECES` | `Pieces` | `Pieces{...}` | no piece |
| `NO_DECLASSIFIED` | `Declassified` | `Declassified{...}` | no declassify point |
| `NO_REGISTERS` | `Registers` | `Registers{...}` | no register |
| `NO_EXTENTS` | `Extents` | `Extents{...}` | no extent |
| `NO_RESULTS` | `Results` | `Results{...}` | no result piece stated, so a call's results take the join and a return is held to nothing |
| `NO_CALLS` | `Calls` | `Calls{...}` | no call model, so every call leaves every register and every address secret when anything is |
| `NO_SITES` | `Sites` | `Sites{...}` | no site, so no address is placed by a symbol |
| `UNDECODED` | `str` | `"bytes no row decodes under the context"` |  |
| `UNDECIDED` | `str` | `"an instruction whose footprint its values and the configuration in force do not decide"` |  |
| `NOWHERE` | `str` | `"a transfer to where no code is"` |  |
| `INDIRECT` | `str` | `"a jump to a target a register holds, which the walk cannot follow"` |  |
| `UNSEEDABLE` | `str` | `"a seed names a register the set's file has no row of, an entry its stream does not hold, a frame slot at an offset where no instruction the walk reaches starts, an access at one past the code, memory or a slot off a symbol or an entry, a global of no symbol, a private, typed or saved extent of no length or in code with no call frames, an inline seed at one past the code, a written seed at an offset where no instruction the walk reaches starts or naming a place its instruction does not write, an aligned seed past the first, of an alignment no power of two from 2 to 2^30 or in code with no call frames, or a frame statement off the aligned origin where no aligned seed states one"` |  |
| `UNTYPED` | `str` | `"a stack type of a signature the stream does not resolve to a count of values"` |  |
| `UNBALANCED` | `str` | `"a value popped past the bottom of the operand stack or its block's, a popped value named past what the instruction pops, or control joining at two heights of the stack"` |  |
| `UNSTRUCTURED` | `str` | `"blocks the code does not close in order, a depth past every block open, or code past its body's block"` |  |
| `TIMED` | `str` | `"code of a typed stream whose set classifies its rows' timing, which no class states over the values a row pops"` |  |
| `MISPLACED` | `str` | `"a declassify point at an offset where no instruction the walk reaches starts, or where one starts of another length than the point states"` |  |
| `UNTOUCHED` | `str` | `"a declassify point naming a place the instruction at its offset does not read before it or write after it, or memory off a symbol it states holds no global's bytes"` |  |
| `UNCALLED` | `str` | `"a call model at an offset where no call or tail call the walk reaches starts, or a second model at one"` |  |
| `UNANCHORED` | `str` | `"a call model whose preserved registers omit the stack pointer"` |  |
| `UNWRITTEN` | `str` | `"a call model naming a register the set's file has no row of, an extent off both a register and a symbol, off a symbol and stated to hold no global's bytes, or off an entry with another base or that is no function's own, or as written one reading zero or sharing storage with one it names preserved"` |  |
| `UNACCEPTED` | `str` | `"a call model accepting a secret in a register it names no argument, or in an extent it names no read"` |  |
| `UNPOPPED` | `str` | `"a call model naming a popped value past what its call pops"` |  |
| `UNACCESSED` | `str` | `"an access seed at an offset within an instruction, or naming a memory access the instruction at its offset does not make"` |  |
| `UNSITED` | `str` | `"a site out of ascending order, at one past the code, at an offset within an instruction, or naming an operand past its instruction's"` |  |

## Types

### Extent

```mach
pub rec Extent {
    base:      masc.core.register.Id;
    symbol:    u32;
    offset:    i64;
    length:    u64;
    no_global: bool;
    entry:     opt[Entry];
}
```

a memory extent from a register's value or a symbol's address plus an offset

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `masc.core.register.Id` | the register holding the address, register.NONE for one off a symbol or an absolute address |
| `symbol` | `u32` | the caller's handle of the symbol whose address it is off, as a site names it, operand.NO_SYMBOL for none. an extent names a base or a symbol, never both |
| `offset` | `i64` | added to it |
| `length` | `u64` | the bytes it covers |
| `no_global` | `bool` | the producer's claim, trusted as a seed is, that none of its bytes is a global's, as a copy the caller's frame holds of an argument passed by reference, so the walk keeps it apart from every access it places off a symbol. never set on one off a symbol. false keeps the rule that one off a register may alias a global |
| `entry` | `opt[Entry]` | in a call model or a written seed at a call of a typed stream, the local holding the address, as `base` names a register, none for any other. an entry of a space the set states as a function's own, as wasm's locals, named with neither a base nor a symbol |

### Global

```mach
pub rec Global {
    symbol: u32;
    offset: i64;
    length: u64;
}
```

the bytes of a global, off a symbol's address

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `u32` | the caller's handle of the symbol, as a site names it, never operand.NO_SYMBOL |
| `offset` | `i64` | added to its address |
| `length` | `u64` | the bytes it covers, 0 for a length the caller does not know |

### Entry

```mach
pub rec Entry {
    space: u16;
    index: u32;
}
```

an entry of one of a typed stream's index spaces, as a wasm function's param is a local

| Field | Type | |
| :--- | :--- | :--- |
| `space` | `u16` | the set-local index space (`operand.Typed.space`) |
| `index` | `u32` | the entry's index in it |

### Slot

```mach
pub rec Slot {
    at:     u64;
    extent: Extent;
    origin: Origin;
}
```

a frame slot: an extent off the value its base register holds where an instruction starts, as a spill slot off sp or
fp once the prologue has moved them, or off the aligned origin

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `extent` | `Extent` | the slot, its base the stack pointer where `origin` is aligned |
| `origin` | `Origin` | entry for an extent off its base register's value, aligned for one off the value the prologue realigns the stack pointer to (`Aligned`), wherever the instruction is |

### Origin

```mach
pub tag Origin: u8 {
    entry;
    aligned;
    base: Entry;
}
```

which value a frame statement's offset is added to

| Case | Payload | |
| :--- | :--- | :--- |
| `entry` |  | the stack pointer's value on entry, as every frame slot is named where the frame does not realign |
| `aligned` |  | the value the prologue realigns it to, the aligned origin `Seed.aligned` states, as each slot a realigned frame addresses off the stack pointer after its prologue is named |
| `base` | `Entry` | in code of a typed stream, which has no stack pointer, the value of the entry holding the frame's base, as a wasm function's frame base local, which its frame code sets once and nothing else writes. every frame statement of one function names the same entry |

### Aligned

```mach
pub rec Aligned {
    offset: i64;
    align:  u64;
}
```

the producer's statement that the frame realigns the stack pointer: the value the stack pointer holds at `offset`
from its value on entry, rounded down to a multiple of `align`, the aligned origin. the walk names that value wherever
an instruction's relation computes it, a bitwise and by minus `align`, an immediate or a register holding that
number, of a register holding the stack pointer's value on entry plus `offset`, and nowhere else: so a statement
naming no value the code computes leaves every access off the stack pointer after the realign placed nowhere. the
origin lies from `align` - 1 bytes below the stack pointer's value on entry plus `offset` up to it, so an extent off
it at offset o of n bytes lies within o + `offset` - (`align` - 1) and o + `offset` + n of the value on entry (`span`)

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `i64` | added to the stack pointer's value on entry, the value the realign rounds down |
| `align` | `u64` | the alignment, a power of two of at least 2 |

### Seed

```mach
pub tag Seed: u8 {
    register: masc.core.register.Id;
    memory:   Extent;
    entry:    Entry;
    frame:    Slot;
    symbol:   Global;
    access:   Access;
    private:  Private;
    after:    Written;
    within:   Within;
    pointer:  Pointer;
    fixed:    masc.core.register.Id;
    switch:   u64;
    local:    Local;
    typed:    Private;
    inline:   u64;
    saved:    Private;
    piece:    Piece;
    aligned:  Aligned;
}
```

where a secret is when the code starts, or for a frame slot from where its instruction starts, or from where an
instruction leaves one, or whether one is in what an access reads

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | a register's value |
| `memory` | `Extent` | the bytes of an extent off a register's value on entry, or of an absolute address, never off a symbol or an entry |
| `entry` | `Entry` | the value of an index space entry of a typed stream |
| `frame` | `Slot` | the bytes of a frame slot, which hold a secret each time the walk reaches its instruction, before it runs |
| `symbol` | `Global` | the bytes of a global, secret for the whole function: a load overlapping them reads a secret, and a store of a public value never makes them public, as no store does |
| `access` | `Access` | the secrecy of what one memory access of one instruction reads, which the walk takes in place of the extents it holds when it does not place the access off a symbol or in the frame |
| `private` | `Private` | a frame extent no access the walk does not place in the frame reaches, for the whole function, which states no secret of its own |
| `after` | `Written` | a place an instruction writes, which holds a secret each time the walk reaches it, once it has run |
| `within` | `Within` | the frame range one memory access of one instruction reaches, which the walk places it in |
| `pointer` | `Pointer` | an instruction loading a pointer whose pointee the producer states, which every access off the address it loads takes as an access seed's statement |
| `fixed` | `masc.core.register.Id` | a register holding no secret at entry, as every function holds it, in which no instruction of the code may leave one, refused worded `ct.FIXED` |
| `switch` | `u64` | where an instruction starts that is the code's own switch of the timing mode, the one instruction that may write a register a state value is held in or the state a switch of the set sets, any other refused worded `ct.SWITCHED` |
| `local` | `Local` | a frame local whose address escapes, one object, which an access through a pointer into it stays within, and whether the producer states its type, its every byte the typed seeds do not state public being of a secret type |
| `typed` | `Private` | bytes of a frame local its type lays out as public, so a secret every statement types secret and a callee's writes do not reach them |
| `inline` | `u64` | where an instruction of an inline block starts, whose accesses the walk places in the frame only below the stack pointer's value on entry, at an offset and of a length it knows, and in code of a typed stream nowhere |
| `saved` | `Private` | bytes of the function's own frame only its frame code writes, a register save's slot, which the epilogue restores the register from |
| `piece` | `Piece` | the bytes of a register's value that hold a secret, as a piece of an argument carrying a secret member and a public one, the rest of it public. a register the walk holds whole is secret where any byte is |
| `aligned` | `Aligned` | the frame realigns the stack pointer, the aligned origin the frame statements of origin aligned are off, at most one |

### Piece

```mach
pub rec Piece {
    register: masc.core.register.Id;
    secret:   u64;
}
```

the bytes of a register's value that may hold a secret, as a statement of a piece of an argument or a result names
them

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `secret` | `u64` | bit k for its k-th byte from its least significant, which may hold a secret, the bytes past the 64th secret where any byte is |

### Pieces

```mach
pub rec Pieces {
    at:  *Piece;
    len: u32;
}
```

pieces as a pointer to the caller's rows and a count

### Pointer

```mach
pub rec Pointer {
    at:     u64;
    secret: bool;
}
```

the producer's statement that an instruction loads a pointer of a type that states its pointee's secrecy, as an
inline block's `mov rax, {s}` loads the value of a `*^u64` local. where the instruction writes one register, which it
does not read, from the one memory access it makes, every access the walk places off that register's value at any
offset, and off no symbol and in no frame slot, reads and writes as `secret` states where no access seed decides: a
store of a secret through it is refused worded `ct.STORED` when it is not. a trusted claim as an access seed is

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `secret` | `bool` | whether what the pointer reaches holds a secret |

### Within

```mach
pub rec Within {
    at:     u64;
    access: Accessor;
    offset: i64;
    length: u64;
    origin: Origin;
}
```

the producer's statement that every byte one memory access of an instruction reaches lies within a range of the
function's own frame, as each access of a loop a copy or fill of a frame slot was made into reaches the range the
copy or fill moved, which the walk cannot place from the address an index moves. named off the stack pointer's value
on entry, as the walk names every frame slot, or in code of a typed stream off its frame base (`Origin.base`). the
walk places the access there in place of its address, known only to lie within it (`Held.within`), so a store holds
the whole range when it may write a secret and makes none of it public, and a load reads what the range holds, or
exactly there where the range is no longer than what the access reaches, as a typed stream's producer states each
access of a frame slot at an offset it knows. the walk does not prove the address. a store's range counts as written
by the function, as its loop writes every byte of it before it leaves

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `access` | `Accessor` | the access |
| `offset` | `i64` | the range's first byte, added to the value `origin` names |
| `length` | `u64` | the bytes of the range, never 0 |
| `origin` | `Origin` | which value `offset` is from |

### Private

```mach
pub rec Private {
    offset: i64;
    length: u64;
    origin: Origin;
}
```

the producer's statement that bytes of the function's own frame are private: its own slot whose address never
escapes, so a pointer from outside the function, a callee or memory the walk does not place never reaches it. named
off the stack pointer's value on entry, as the walk names every frame slot, so it holds at every instruction however
the prologue moves sp and fp, or in code of a typed stream off its frame base

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `i64` | added to the value `origin` names, as -24 for a slot 24 bytes below the stack pointer's value on entry |
| `length` | `u64` | the bytes it covers, never 0 |
| `origin` | `Origin` | which value `offset` is from |

### Local

```mach
pub rec Local {
    offset: i64;
    length: u64;
    stated: bool;
    origin: Origin;
}
```

the producer's statement of a frame local whose address escapes: its own slot, one object, named off the stack
pointer's value on entry as the walk names every frame slot, or in code of a typed stream off its frame base

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `i64` | added to the value `origin` names |
| `length` | `u64` | the bytes it covers, never 0 |
| `stated` | `bool` | whether the producer states its type, so every byte of it no typed seed states public is of a secret type |
| `origin` | `Origin` | which value of the stack pointer `offset` is from |

### Accessor

```mach
pub tag Accessor: u8 {
    operand: u8;
    index:   u32;
}
```

which memory access of an instruction an access seed names

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | each access of the operand it is through, by the operand's position: a memory operand, or a register operand an access's address is in, as a register machine's. the position is of the instruction as it was written, so one the builder compressed is named as built, by its base row (`compress.written`), as the listing prints it, and an access seed on `sd`'s base names `c.sdsp`'s sp |
| `index` | `u32` | the access by its position in the instruction's footprint (`footprint.Footprint.memory`), for one no operand names, as a wasm load whose address it pops |

### Access

```mach
pub rec Access {
    at:     u64;
    access: Accessor;
    secret: bool;
}
```

the producer's statement of what one memory access of an instruction reads, as its secrecy types state a load through
a pointer. it holds each time the walk reaches its instruction, for an access the walk places off no symbol and in no
frame slot, the extent rule standing for one it does

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `access` | `Accessor` | the access |
| `secret` | `bool` | whether what it reads may hold a secret. what an atomic read-modify-write or compare-exchange returns is what it reads. a store through it of a value that may hold a secret is refused when it is not, worded `ct.STORED` |

### Written

```mach
pub rec Written {
    at:    u64;
    place: Place;
}
```

the producer's statement that an instruction leaves a secret, whatever it reads, as a call of a callee given nothing
secret returns one, or a load the walk places reads one no extent holds. it mirrors a `Declassify` on side `after`: it
holds each time the walk reaches the instruction, past the row's effect, a call's model and any declassify point
there, so it overrides what they leave

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `place` | `Place` | what holds the secret, a place the instruction writes as a point after it names one. a register taints each row overlapping it as a write does. a call writes every register but a program counter and those its model preserves, every extent its model writes or does not keep, and with no model every extent, and in code of a typed stream with no model every entry, and with one every entry but a function's own |

### Secrets

```mach
pub rec Secrets {
    at:  *Seed;
    len: u32;
}
```

seeds as a pointer to the caller's rows and a count

### Place

```mach
pub tag Place: u8 {
    register: masc.core.register.Id;
    memory:   Extent;
    entry:    Entry;
    value:    u32;
    frame:    Extent;
}
```

what a declassify point makes public

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the value of a register row of the set's file, a row as footprints name it, so x86's zf and not rflags |
| `memory` | `Extent` | the bytes of an extent, of a known length, off the register an access of the instruction is formed from, or off a symbol an access of it is placed by |
| `entry` | `Entry` | the value of an index space entry of a typed stream |
| `value` | `u32` | a value of a typed stream's operand stack, by depth from its top, 0 the top |
| `frame` | `Extent` | the bytes of a frame slot off a register's value where the instruction starts, of a known length, which an access of the instruction through any register holds whole once the walk places both |

### Side

```mach
pub tag Side: u8 {
    before;
    after;
}
```

which side of its instruction a declassify point is on

| Case | Payload | |
| :--- | :--- | :--- |
| `before` |  | the instruction reads the place as public, which holds what it held after the instruction unless the instruction writes it, as a branch reads a guard's condition |
| `after` |  | the instruction writes the place and it holds no secret from there until it is written again, as a compare leaves its result, or a spill the slot it stores |

### Declassify

```mach
pub rec Declassify {
    at:     u64;
    length: u64;
    side:   Side;
    place:  Place;
}
```

where a value becomes public: a declassify point, which removes the secret from one value at one place and never
makes a row's timing independent of its inputs

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the instruction starts |
| `length` | `u64` | the bytes of the instruction, which the one decoded at `at` must take, so a point never stands on another instruction than its own |
| `side` | `Side` | which side of it |
| `place` | `Place` | what it makes public, a place the instruction reads for a point before it and writes for one after it. a register after it only where its write keeps no bits above it. the walk does not check that the instruction copies one read, so a point after one computed of several publishes all of them: mirl's selection never fuses a declassify into another operation, which its points rest on |

### Declassified

```mach
pub rec Declassified {
    at:  *Declassify;
    len: u32;
}
```

declassify points as a pointer to the caller's rows and a count, in any order, more than one at an offset allowed

### Registers

```mach
pub rec Registers {
    at:  *masc.core.register.Id;
    len: u32;
}
```

registers as a pointer to the caller's ids and a count

### Extents

```mach
pub rec Extents {
    at:  *Extent;
    len: u32;
}
```

extents as a pointer to the caller's rows and a count, each off the value its base register or local holds where the
call starts, as a frame slot off sp or fp, or off no register for an address

### Call

```mach
pub rec Call {
    at:              u64;
    accepted:        Pieces;
    accepted_reads:  Extents;
    accepted_popped: masc.core.operand.Positions;
    preserved:       Registers;
    arguments:       Registers;
    reads:           Extents;
    stated:          bool;
    written:         Registers;
    results:         Results;
    writes:          Extents;
    kept:            Extents;
    pointed:         Registers;
    keeps:           bool;
    owned:           Extents;
    follows:         bool;
    follows_reads:   Extents;
    follows_writes:  Extents;
}
```

what the caller states of the callee of one call site, a trusted claim the walk reads in place of the callee it does
not see. what it accepts a secret in is sound only of a callee checked constant time in those, or one the toolchain
proves so, and the walk refuses the call when a secret reaches the callee through anything else. the join of a call
is whether its arguments, the extents it reads and any memory it does not keep may hold a secret, which is what the
callee may compute from. a callee that takes a secret buffer through a pointer but no secret length accepts the
buffer's extent and not the length's register

one record states a call of either form, a form naming only what its code has. machine code passes arguments in
registers the walk cannot tell from any other, so a model of it names `arguments` and `accepted` and leaves
`accepted_popped` none. a typed stream has no registers and its signature states what a call passes, so every value
the call pops is an argument, a model of its code names only those it accepts, and no register in any of its lists.
every other field means the same of both, its extents off a local where machine extents are off a register

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the call starts: a call, or a tail call, a jump whose target the walk does not follow, as it follows no call's, and after which the path ends. in code of a typed stream a tail call is one its row states, as return_call |
| `accepted` | `Pieces` | the argument registers the callee is checked to take a secret in, each one `arguments` names, and the bytes of each it takes one in, as a piece of an argument carrying a secret member and a public one takes one only in the secret member's bytes, none for a callee not checked |
| `accepted_reads` | `Extents` | the extents of `reads` the callee is checked to take a secret in, each within one `reads` names, none for a callee not checked |
| `accepted_popped` | `masc.core.operand.Positions` | the values of what the call pops the callee is checked to take a secret in, none for a callee not checked: bit n the value at depth n from the top of what it pops and the last bit every value past it, as `ct.Inputs` is to name a popped value. what chooses the callee of an indirect call counts, at depth 0 where it is on top, and a secret there is refused as any target's is. each names a value the call pops. a callee ignoring a param is modeled by accepting it, a claim of the same proof |
| `preserved` | `Registers` | the registers holding after the call what they held once the call instruction ran, its link written, each with the rows lying within it. the stack pointer is one, holding what it held before the call instruction, as the callee's return undoes what the call pushes. a program counter's row, as x86's rip, holds what the call instruction left, the return point the walk goes on from. none on a typed stream, whose locals and lower stack no callee reaches |
| `arguments` | `Registers` | the registers the callee reads its arguments from |
| `reads` | `Extents` | the memory the callee may read that the model keeps, as a buffer in the caller's frame a pointer argument reaches. memory it does not keep is read whatever this names |
| `stated` | `bool` | whether the callee reads memory this does not name only through accesses its own walk takes the stated secrecy of, so a secret it may reach there joins the call and is accepted. a claim of the same proof as acceptance, the callee checked constant time against that obligation, which the producer states only with that proof and the walk does not check |
| `written` | `Registers` | the registers the callee leaves its results in or clobbers, each secret after the call but the rows of `results`. a register stated neither preserved nor written is secret after the call when anything is before it, as with no model |
| `results` | `Results` | the result pieces the callee's declaration states, each in a register `written` names, NO_RESULTS for a call of no declared callee. where the call trusts its callee (`stated`), checked to leave them as the declaration states them, a public piece's register and every row sharing storage with it are public after the call and a secret piece's secret, a claim of the same proof as acceptance. else each takes the join |
| `writes` | `Extents` | the memory the callee may write, which takes the join, the kept memory it writes included |
| `kept` | `Extents` | the memory the callee leaves as it was but where `writes` names. every other byte may be written with the join, globals included, a global of a typed stream being every entry of a space that is not a function's own |
| `pointed` | `Registers` | the argument registers holding a pointer the callee's declaration states reaches storage holding no secret, which it reads as public: the frame local such a pointer points into, as `reads` names it, holds no secret where the call starts, or the call is refused, worded `ct.POINTED`. a claim of the same proof as acceptance |
| `keeps` | `bool` | whether the callee writes no memory, so every byte holds after the call what it held before, `writes` and `kept` stating none, as the page probe a prologue calls. a claim of the same proof as acceptance |
| `owned` | `Extents` | the memory the callee takes as its own frame, as the bytes of the caller's outgoing argument area no argument of the call fills: the callee may write them and reads nothing they held at the call, as it reads nothing below the stack pointer, so a secret held there neither joins the call nor refuses it. a claim of the convention, which the producer states and the walk does not check |
| `follows` | `bool` | whether the callee forms its results from its arguments alone, reading no memory but where they are and calling nothing, each argument in a register `arguments` names, a value the call pops or the bytes of `follows_reads`, so where the call trusts it (`stated`) and none of those holds a secret where the call starts, every piece of `results`, every value it pushes and every byte of `follows_writes` holds none after it, whatever `results` states, and secret where one did. it writes no memory but `follows_writes`, so every other byte holds after it what it held before, whatever `writes` and `kept` state. a claim of the same proof as acceptance |
| `follows_reads` | `Extents` | where `follows` holds, the memory holding the arguments the call passes there, as an argument on the stack or the copy of one passed by reference |
| `follows_writes` | `Extents` | where `follows` holds, the memory the callee leaves its result in, the whole of a result returned by reference |

### Result

```mach
pub rec Result {
    register: masc.core.register.Id;
    secret:   u64;
}
```

a piece of a result a function's declaration states, left in a register at its return. a byte of the register the
declaration states public holds no secret in any bit, and the bytes past the piece the convention leaves undefined
are public where the whole piece is

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register it is left in |
| `secret` | `u64` | bit k for the k-th byte of the register from its least significant, which the declaration states may hold a secret, the bytes past the 64th secret where any byte is |

### Results

```mach
pub rec Results {
    at:     *Result;
    len:    u32;
    memory: Extents;
    stack:  opt[masc.core.operand.Positions];
}
```

result pieces as a pointer to the caller's rows and a count, and the bytes of a result returned by reference the
declaration states public

| Field | Type | |
| :--- | :--- | :--- |
| `memory` | `Extents` | extents off the register the result's address arrives in, each bytes the declaration states public, which every return and tail call leaves holding no secret the function put there, its own walk taking the register's value on entry, and a call that trusts its callee leaves holding what they held before it, the buffer's bytes the caller passes the address of. NO_EXTENTS for a result returned by value |
| `stack` | `opt[masc.core.operand.Positions]` | in code of a typed stream, the values the declaration states may hold a secret among those a return leaves or a call pushes, bit n the value at depth n from the top and the last bit every value past it, each value at a depth whose bit is clear held to hold no secret at every return, and a call that trusts its callee pushing each as its bit states. none where no declaration states them |

### Calls

```mach
pub rec Calls {
    at:  *Call;
    len: u32;
}
```

call models as a pointer to the caller's rows and a count, in any order, one at an offset

### Site

```mach
pub rec Site {
    at:       u64;
    operand:  u8;
    leaves:   bool;
    fixup:    masc.core.operand.FixupKind;
    symbol:   u32;
    addend:   i64;
    partner:  u64;
    constant: bool;
}
```

a symbolic operand of the code the caller encoded, the fixup its builder left there, which the walk places a
symbol's address by

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where its instruction starts |
| `operand` | `u8` | the operand it fills, of the instruction as it was written, its base row for one the builder compressed, as an access seed's |
| `leaves` | `bool` | of a jump's target, whether its symbol is no label of this code, so the jump is a tail call, whose field the linker has yet to fill. false for a branch to a label of this code left to the linker to relax, whose field holds the distance the builder laid out |
| `fixup` | `masc.core.operand.FixupKind` | the set-local fixup kind |
| `symbol` | `u32` | the caller's handle of its symbol. two handles name objects known apart, so a caller resolves a symbol an equate or an alias names to the handle of what it names |
| `addend` | `i64` | what the operand adds to the symbol, as `sym+8` states 8, before the builder measures it from where its relocation does |
| `partner` | `u64` | for a kind whose relocation names a partner (`reloc.PARTNER`), where the instruction starts whose site's address it takes, as risc-v's pcrel_lo12 names the label of its auipc. 0 for any other |
| `constant` | `bool` | whether its symbol is code or data the program never writes, as a constant pool's, so no store and no callee reaches it and it holds only what a seed of its own symbol says |

### Sites

```mach
pub rec Sites {
    at:  *Site;
    len: u32;
}
```

sites as a pointer to the caller's rows and a count, in ascending order of offset

### Code

```mach
pub rec Code {
    set:   *masc.core.set.Set;
    data:  *u8;
    len:   usize;
    sites: Sites;
}
```

encoded code of one function, the bytes the caller encoded. code of a typed stream is the instructions of the
function's body, read under a context whose stream the caller has entered into that function

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `*masc.core.set.Set` | the instruction set it is encoded in |
| `data` | `*u8` | its bytes |
| `len` | `usize` | how many |
| `sites` | `Sites` | the fixups the builder left in it, NO_SITES for none |

### Finding

```mach
pub rec Finding {
    offset:  u64;
    refusal: masc.core.ct.Refusal;
}
```

a secret the walk found where constant-time code may hold none

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | where the instruction that refuses it starts |
| `refusal` | `masc.core.ct.Refusal` | the one refusal record, worded once |

### Unread

```mach
pub rec Unread {
    message: str;
    offset:  u64;
}
```

code the walk could not follow

| Field | Type | |
| :--- | :--- | :--- |
| `message` | `str` | why, as bytes no row decodes or a transfer to where no code is |
| `offset` | `u64` | where |

### Verdict

```mach
pub tag Verdict: u8 {
    clear;
    refused: Finding;
    unread:  Unread;
    unguaranteed;
}
```

what the walk finds of a function

| Case | Payload | |
| :--- | :--- | :--- |
| `clear` |  | no secret reaches what it may not |
| `refused` | `Finding` | the first secret that does |
| `unread` | `Unread` | the code cannot be followed, so nothing is decided |
| `unguaranteed` |  | no secret reaches a control transfer or an address, and the set cannot guarantee any instruction's timing, so no row's latency was asked, which the caller warns of, worded `ct.UNGUARANTEED`, and never refuses |

