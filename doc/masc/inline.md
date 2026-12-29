[masc](README.md) / **inline**

# masc.inline

inline assembly for mach: parsing and effects at sema time, encoding after register allocation

a consumer hands masc the text of an inline block and its operands, each
by name, what it may be placed in and how the block uses it. `parse` reads
the text under the context the enclosing function runs under, in the dialect
of the object format it will be encoded into, into a block,
or refuses it with diagnostics at their spans in the caller's file. `effects`
answers the footprint of the whole block, which the allocator reads as it
reads an instruction's, and `encode` writes the block through the builder
once every operand has its location.

a block is text in the set's source dialect and established syntax, one
statement after another: instructions, numbered labels, as `1:`, which the
block's own branches name as `1b` and `1f`, and the set's integer data
directives, as `.word 0xd503201f`, for an encoding no row names. a data
directive may declare the registers its bytes write, as `.byte 0x0f, 0x31
:: writes(rax, rdx)`, since nothing reads what raw bytes do. a state
directive of the dialect, as x86's `.code32`, sets an axis the set switches
within an object for the statements after it, which are read, footprinted
and encoded under the block's context at that state, as the assembler reads
them. the block ends at the state it starts at, so the code after it is read
as it was made. an operand is
written `{x}`, where an instruction takes a whole operand, and only a name
the consumer declares is one: any other braced text is the syntax's own, as
aarch64's `{v0.16b}` list. a name of memory stands for the whole address
where the set spells one across several operands, as aarch64's `ldr x1, {m}`
for `[sp, #16]` or risc-v's `ld a0, {m}` for `16(sp)`, its base and its
displacement in whichever row's form the displacement fits.

every statement is read by the set's one parser, the name standing for a
value the reader asks of the block rather than one the text spells. parse
reads each name as a probe of its constraint, refusing it at its span where
the operand the instruction takes there does not admit every value the
constraint does, so a location the allocator later chooses within the
constraint always encodes. a chosen operand is settled as the block is
read: it starts at the first place its choice offers, an immediate, then a
register, then memory, a statement that refuses it at one moves it to the
next, and every statement is read again, so it ends at the first place
every statement naming it takes. a statement that refuses its registers
but admits part of them, a class viewed in their low bits or fewer
members, settles it at the largest part before memory. effects reads the block the same way and leaves
each name's operand without a value, so the footprint is the block's own
registers, flags, accesses, stack and control, and what a name's operand
does is the role the consumer stated for it. encode reads the block again
with each name standing for its location, so the rows, the aliases and the
sequences it takes are those the assembler takes for the same text, and
writes it at the builder's cursor: a numbered label is a label of the
builder no other block or function names, and a symbol, named in the text
or a location, becomes a relocation as any other operand's does.

Source: [`src/inline.mach`](../../src/inline.mach)

Uses types from [`masc.build.refusal`](build/refusal.md), [`masc.build.state`](build/state.md), [`masc.core.diagnostic`](core/diagnostic.md), [`masc.core.footprint`](core/footprint.md), [`masc.core.operand`](core/operand.md), [`masc.core.query`](core/query.md), [`masc.core.register`](core/register.md), [`masc.core.set`](core/set.md), [`masc.core.state`](core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Block`](#block) | `rec` | a parsed block: its text and what masc reads it as, which only masc reads |
| [`Immediate`](#immediate) | `rec` | what an immediate operand may hold |
| [`Choice`](#choice) | `rec` | what a chosen operand may be placed in, tried in order: an immediate where `constant`, a register of `class` where `register`, then memory |
| [`Registers`](#registers) | `rec` | registers of one class an operand may be placed in: the members the view holds numbered from `first`, `count` of them, but the numbers `excluded` lists, a range as a row operand's register range states one |
| [`Constraint`](#constraint) | `tag` | what an operand of a block may be placed in |
| [`Operand`](#operand) | `rec` | an operand of a block |
| [`Operands`](#operands) | `rec` | operands as a pointer to the consumer's rows and a count |
| [`Diagnostics`](#diagnostics) | `rec` | diagnostics as a pointer to rows and a count, each at its span in the caller's file, which `diagnostics_dnit` gives back |
| [`Location`](#location) | `def` | where an operand lies once allocated, as the set's operand values state it: a register, memory, a constant or a symbol |
| [`Locations`](#locations) | `rec` | locations as a pointer to rows and a count, one per operand in the order the block was parsed with |
| [`Use`](#use) | `rec` | an instruction of a block that names an operand, as an encode wrote it |
| [`Reference`](#reference) | `rec` | a symbolic operand of an instruction of a block, as an encode wrote it |
| [`Encoded`](#encoded) | `rec` | what an encode wrote, which a consumer that reads the code again tells its instructions apart by |

| Functions | |
| :--- | :--- |
| [`encoded_init`](#encoded_init) | nothing written yet, `encoded_dnit` gives it back |
| [`encoded_dnit`](#encoded_dnit) | the storage of `e` given back |
| [`available`](#available) | whether set `s` reads inline blocks: a machine set, with a register file, a syntax and no typed stream |
| [`diagnostics_dnit`](#diagnostics_dnit) | every diagnostic of `d`, and what each requires, given back to `a`, the allocator `parse` was given |
| [`whole`](#whole) | every member of class `class` the view holds |
| [`holds`](#holds) | whether `m` admits register `reg` under the context `ctx`: a member of its class the view holds, in its range and not among the numbers it excludes |
| [`dnit`](#dnit) | everything the block holds given back, its text included |
| [`parse`](#parse) | the block `text`, whose first byte is at `origin` in the caller's file, read in set `s` under the context `ctx` the enclosing function runs under, which outlives the block, its operands `operands`, copied |
| [`placed_as`](#placed_as) | where operand `k` of a parsed block is placed: its constraint, a chosen one's settled place |
| [`written`](#written) | whether a statement of block `b` writes, or may write, the operand at position `k`: one whose instruction's role at the place its name stands is a write, or holds no role a reader can take whole, or, for an operand placed in memory, one that writes any memory, as a store whose address the name spells across several holes states the write in its effect and not at a hole |
| [`admits`](#admits) | whether block `b` takes the address `at` for its memory operand `k`: whether each statement that names the operand has a row that holds the address, its base and its displacement as they are, with every other operand anywhere its constraint admits |
| [`effects`](#effects) | the footprint of the whole block `b`, filled into `fp`, which is over the set's register file: every register and flag its own instructions read, write and leave unspecified, the memory they access, the union of their orders (effect.joined), what they do to the stack pointer, where control leaves the block and every kind of transfer it makes on the way, each name's operand left out, as the consumer states its role |
| [`switches`](#switches) | whether a directive of block `b` puts statements at another state, as x86's `.code32` |
| [`encode`](#encode) | block `blk` written through the builder at its cursor, under the context the builder writes under, each operand at its location in `locations`: a location outside its operand's constraint is refused before anything is written, and the block read again with each name its location, so a row, an alias or a sequence is chosen as the assembler chooses it for that text |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNCOUNTED` | `u32` | `0xffff_ffff` | an encode's count of the instructions a block wrote where a data directive stops it, as the set decodes no count of its bytes |
| `UNAVAILABLE` | `str` | `"inline assembly is not available on this instruction set"` |  |
| `UNDECLARED` | `str` | `"the block declares no operand of this name"` |  |
| `OUTSIDE` | `str` | `"the instruction does not admit every value of this operand's constraint here"` |  |
| `UNFIT` | `str` | `"the location is outside its operand's constraint"` |  |
| `UNLIKE` | `str` | `"the location is of another kind than the operand the instruction takes here"` |  |
| `LOCATIONS` | `str` | `"the locations are not one per operand of the block"` |  |
| `FORMAT` | `str` | `"the builder is of another object format than the block was read in"` |  |
| `NAMED_LABEL` | `str` | `"the label is defined by name, and a block defines numbered labels only"` |  |
| `UNDEFINED` | `str` | `"the block does not define this numbered label there"` |  |
| `DIRECTIVE` | `str` | `"a block does not read this directive"` |  |
| `ASSIGNMENT` | `str` | `"a block gives no name a value, state the value where it is used"` |  |
| `WIDTH` | `str` | `"the directive's width does not hold this value"` |  |
| `UNIT` | `str` | `"the directive's bytes are not a whole number of the set's instruction unit, so every instruction after it is misaligned"` |  |
| `DECLARATION` | `str` | `"the declaration of what the directive writes is malformed"` |  |
| `DUPLICATE` | `str` | `"the block declares this operand twice"` |  |
| `UNSWITCHED` | `str` | `"the set does not switch this state within an object"` |  |
| `UNRETURNED` | `str` | `"the block ends at another state than it starts at"` |  |
| `UNSTATED` | `str` | `"the block's selection does not take this state"` |  |

## Types

### Block

```mach
pub rec Block {
    text:   View;
    set:    *masc.core.set.Set;
    parsed: ptr;
}
```

a parsed block: its text and what masc reads it as, which only masc reads

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `View` | the block's text as the consumer wrote it, its text form, held by the block |
| `set` | `*masc.core.set.Set` | the instruction set it is read in |
| `parsed` | `ptr` | masc's reading of it, which `dnit` gives back |

### Immediate

```mach
pub rec Immediate {
    bits:     u8;
    signed:   bool;
    symbolic: bool;
    value:    opt[i64];
}
```

what an immediate operand may hold

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `u8` | how many bits its value has |
| `signed` | `bool` | whether it is read as signed |
| `symbolic` | `bool` | whether a symbol plus an addend may stand for it |
| `value` | `opt[i64]` | the value where the consumer knows it, which the instruction need admit alone rather than every value of `bits` bits |

### Choice

```mach
pub rec Choice {
    constant:  bool;
    immediate: Immediate;
    register:  bool;
    class:     u16;
}
```

what a chosen operand may be placed in, tried in order: an immediate where `constant`, a register of `class` where
`register`, then memory

| Field | Type | |
| :--- | :--- | :--- |
| `constant` | `bool` | whether the operand is a constant the consumer knows, which `immediate` holds |
| `immediate` | `Immediate` | the kind of immediate that holds it |
| `register` | `bool` | whether a register of `class` may hold it |
| `class` | `u16` | the class of the set's register file, by its handle |

### Registers

```mach
pub rec Registers {
    class:    u16;
    first:    u32;
    count:    u32;
    excluded: masc.core.operand.Numbers;
}
```

registers of one class an operand may be placed in: the members the view holds numbered from `first`, `count` of them,
but the numbers `excluded` lists, a range as a row operand's register range states one. `whole` is every member, and a
chosen operand settles at a part of its class or of a view within it where an instruction admits no more, as xmm0 to
xmm15 at a legacy sse row under avx-512, xmm within the ymm class at an sse row, k1 to k7 at an evex write mask, p0 to
p7 at an sve governing predicate, or x8 to x15 at a risc-v compressed row

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `u16` | the class of the set's register file, by its handle |
| `first` | `u32` | the lowest number admitted |
| `count` | `u32` | how many numbers are admitted from first, 0 for every number to the last member the view holds |
| `excluded` | `masc.core.operand.Numbers` | the numbers within the range never admitted, static or held by the block that settled them |

### Constraint

```mach
pub tag Constraint: u8 {
    register: Registers;
    memory;
    immediate: Immediate;
    chosen:    Choice;
}
```

what an operand of a block may be placed in

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `Registers` | a register of these |
| `memory` |  | memory the block addresses |
| `immediate` | `Immediate` | a constant of this kind |
| `chosen` | `Choice` | the first of the choice's places the instruction takes at every name of the operand, which `parse` settles and `placed_as` answers |

### Operand

```mach
pub rec Operand {
    name:       str;
    constraint: Constraint;
    role:       masc.core.operand.Role;
}
```

an operand of a block

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | how the text names it |
| `constraint` | `Constraint` | what it may be placed in |
| `role` | `masc.core.operand.Role` | how the block uses it, as an instruction's operand role states it |

### Operands

```mach
pub rec Operands {
    at:  *Operand;
    len: u32;
}
```

operands as a pointer to the consumer's rows and a count

### Diagnostics

```mach
pub rec Diagnostics {
    at:  *masc.core.diagnostic.Diagnostic;
    len: u32;
}
```

diagnostics as a pointer to rows and a count, each at its span in the caller's file, which `diagnostics_dnit`
gives back

### Location

```mach
pub def Location: masc.core.operand.Value
```

where an operand lies once allocated, as the set's operand values state it: a register, memory, a constant or a symbol

### Locations

```mach
pub rec Locations {
    at:  *Location;
    len: u32;
}
```

locations as a pointer to rows and a count, one per operand in the order the block was parsed with

### Use

```mach
pub rec Use {
    step:    u32;
    operand: u32;
}
```

an instruction of a block that names an operand, as an encode wrote it

| Field | Type | |
| :--- | :--- | :--- |
| `step` | `u32` | how many instructions the block wrote before it, each one the set decodes, a sequence's counted one by one |
| `operand` | `u32` | the operand it names, by its index in the block's operands |

### Reference

```mach
pub rec Reference {
    at:      masc.build.state.Label;
    step:    u32;
    operand: u8;
    symbol:  masc.core.operand.Symbol;
}
```

a symbolic operand of an instruction of a block, as an encode wrote it

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `masc.build.state.Label` | the label at the first instruction its statement wrote |
| `step` | `u32` | how many instructions the statement wrote before it, a sequence's counted one by one |
| `operand` | `u8` | the operand of that instruction it fills, of the row it was written in before the builder relaxes it |
| `symbol` | `masc.core.operand.Symbol` | what fills it: a label of the builder, named where the block's text or a location names it and nameless for a place of the block, what it adds and the fixup kind it is applied as, the operand's default where the text states none |

### Encoded

```mach
pub rec Encoded {
    steps:      u32;
    uses:       std.collections.vector.Vector[Use];
    references: std.collections.vector.Vector[Reference];
}
```

what an encode wrote, which a consumer that reads the code again tells its instructions apart by

| Field | Type | |
| :--- | :--- | :--- |
| `steps` | `u32` | how many instructions the block wrote, each one the set decodes, or UNCOUNTED where a data directive stops the count |
| `uses` | `std.collections.vector.Vector[Use]` | each instruction that names an operand, up to the first data directive, whose bytes no count of instructions follows |
| `references` | `std.collections.vector.Vector[Reference]` | each symbolic operand, in the order of the code, a jump to a symbol the text names among them |

## Functions

### encoded_init

```mach
pub fun encoded_init(a: *std.allocator.Allocator) Encoded
```

nothing written yet, `encoded_dnit` gives it back

### encoded_dnit

```mach
pub fun encoded_dnit(e: *Encoded)
```

the storage of `e` given back

### available

```mach
pub fun available(s: *masc.core.set.Set) bool
```

whether set `s` reads inline blocks: a machine set, with a register file, a syntax and no typed stream

### diagnostics_dnit

```mach
pub fun diagnostics_dnit(a: *std.allocator.Allocator, d: Diagnostics)
```

every diagnostic of `d`, and what each requires, given back to `a`, the allocator `parse` was given

### whole

```mach
pub fun whole(class: u16) Registers
```

every member of class `class` the view holds

### holds

```mach
pub fun holds(ctx: *masc.core.state.Context, m: *Registers, reg: masc.core.register.Id) bool
```

whether `m` admits register `reg` under the context `ctx`: a member of its class the view holds, in its range and not
among the numbers it excludes

### dnit

```mach
pub fun dnit(b: *Block)
```

everything the block holds given back, its text included

### parse

```mach
pub fun parse(a: *std.allocator.Allocator, text: View, origin: masc.core.diagnostic.Position, s: *masc.core.set.Set, ctx: *masc.core.state.Context, format: *mink.catalog.format.Format, operands: Operands) res[Block, Diagnostics]
```

the block `text`, whose first byte is at `origin` in the caller's file, read in set `s` under the context `ctx` the
enclosing function runs under, which outlives the block, its operands `operands`, copied

| Parameter | |
| :--- | :--- |
| **returns** | the block, which `dnit` gives back, or every refusal of its statements at its span in the caller's file, which `diagnostics_dnit` gives back |

### placed_as

```mach
pub fun placed_as(b: *Block, k: u32) Constraint
```

where operand `k` of a parsed block is placed: its constraint, a chosen one's settled place

### written

```mach
pub fun written(b: *Block, k: u32) res[bool, std.allocator.Error]
```

whether a statement of block `b` writes, or may write, the operand at position `k`: one whose instruction's role at
the place its name stands is a write, or holds no role a reader can take whole, or, for an operand placed in memory,
one that writes any memory, as a store whose address the name spells across several holes states the write in its
effect and not at a hole. a block masc cannot read a statement of, or one with a data directive, writes every operand

### admits

```mach
pub fun admits(b: *Block, k: u32, at: Location) res[bool, std.allocator.Error]
```

whether block `b` takes the address `at` for its memory operand `k`: whether each statement that names the operand has
a row that holds the address, its base and its displacement as they are, with every other operand anywhere its
constraint admits. `encode` refuses a block given an address this answers false for, so a consumer whose address does
not fit forms it in a register first and asks nothing more, as a row takes every base alone. false for an operand
placed elsewhere than in memory, or a location that is not memory

### effects

```mach
pub fun effects(b: *Block, fp: *masc.core.footprint.Footprint) res[masc.core.query.Answer[*masc.core.footprint.Footprint], std.allocator.Error]
```

the footprint of the whole block `b`, filled into `fp`, which is over the set's register file: every register and
flag its own instructions read, write and leave unspecified, the memory they access, the union of their orders
(effect.joined), what they do to the stack pointer, where control leaves the block and every kind of transfer it
makes on the way, each name's operand left out, as the consumer states its role. a block that may branch past a write reads the register written as well, as a
write that may keep its old value. its accesses lie in the block and hold until the next effects of it or its release

| Parameter | |
| :--- | :--- |
| **returns** | `fp` when every part is decided, else why not, `fp` then holding nothing: a rule that turns on a name's location, configuration state the block does not set, or a data directive that declares nothing it does, which is opaque. refused only when the allocator cannot hold the footprint |

### switches

```mach
pub fun switches(b: *Block) bool
```

whether a directive of block `b` puts statements at another state, as x86's `.code32`. the state an instruction
enters, as `smstart sm`, is not one, as the block's code leaves it as it runs

### encode

```mach
pub fun encode(blk: *Block, locations: Locations, b: *masc.build.state.Builder, out: *Encoded) err[masc.build.refusal.Refusal]
```

block `blk` written through the builder at its cursor, under the context the builder writes under, each operand at
its location in `locations`: a location outside its operand's constraint is refused before anything is written, and
the block read again with each name its location, so a row, an alias or a sequence is chosen as the assembler chooses
it for that text. its numbered labels are labels of the builder no other block or function names, and a symbol a
location or the text names is relocated as any operand's. `out`, when not nil and made by `encoded_init`, takes what it
wrote

