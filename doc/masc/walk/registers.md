[masc](../README.md) / [walk](README.md) / **registers**

# masc.walk.registers

the secrecy and known values of registers, their rows and their banks

Source: [`src/walk/registers.mach`](../../../src/walk/registers.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.config`](../core/config.md), [`masc.core.effect`](../core/effect.md), [`masc.core.register`](../core/register.md), [`masc.core.state`](../core/state.md).

| Functions | |
| :--- | :--- |
| [`row_index`](#row_index) | the row of register `reg` in the set's file, none for register.NONE or a register the file has no row of |
| [`tainted`](#tainted) | whether register `reg` may hold a secret under `p`: its row, or any member of a tuple |
| [`secret_row`](#secret_row) | whether row `at` may hold a secret under `p`: its own bit, or a tuple's members' |
| [`stored`](#stored) | whether row `at` holds storage the walk keeps secrecy of: neither reading zero nor a tuple, whose members hold its |
| [`stack_row`](#stack_row) | the stack pointer's row: the register the canonical frame address of the first architecture of the code's set the context enters is stated from, effect.NO_ROW when none has call frames |
| [`arch_of`](#arch_of) | the architecture of the code's set the context enters, its first, nil for none |
| [`wide`](#wide) | whether register row `row` holds storage of its own as wide as the stack pointer's, so the value it holds may be a known offset from it |
| [`rebase`](#rebase) | the extent of `length` bytes at `offset` off the value register row `row` holds under `p`: off the stack pointer's value on entry when the walk knows the row's offset from it, else off that version of the row's value |
| [`value_of`](#value_of) | the value register row `row` holds under `p`: a register reading zero holds the number 0, and one the walk knows no offset of is its own version's value at offset 0 |
| [`realigned`](#realigned) | the aligned origin `ins` leaves in the register relation `rel` writes, its bytes `b`, into `w.moved`: a bitwise and, as wide as the stack pointer, of a register holding the stack pointer's value on entry plus the aligned origin's offset by minus its alignment, an immediate or a register holding that number, which rounds that value down to a multiple of the alignment |
| [`copied_row`](#copied_row) | the row of the register whose whole value relation `rel` of `ins`, stating bytes, copies under `p`: the one register a bitwise or, or exclusive or, reads beside another holding the number 0, as aarch64's `mov x19, x8`, an `orr` with xzr |
| [`self_constant`](#self_constant) | the register a relation `rel` of `ins` writes into `w.derived` as public where it writes a constant independent of what it reads because `from` and `with` name the same register, as `pxor x, x`, `sub r, r` or `pcmpeqd x, x` |
| [`derive`](#derive) | row `row` into `w.derived` as written from inputs of which any is secret when `secret` is, one a relation and the stack's delta both write taking either's |
| [`written_secret`](#written_secret) | whether register row `row` the instruction walked writes takes secrecy of its own: its inputs' where `w.derived` holds it, else `value`, whether anything the instruction reads is secret |
| [`operand_secret`](#operand_secret) | whether a register value of operand `op` is secret under `p`, its rows marked in `into`: a register, every member of a list, and a memory value's address registers, which are marked but are no data of the operand |
| [`names_secret`](#names_secret) | whether some register of operand `op`'s value is secret under `p`, its address registers included |
| [`popped_secret`](#popped_secret) | whether the value the instruction pops at depth `pop` less one may hold a secret under `p`, which holds the instruction's pops on top of its stack |
| [`number_bits`](#number_bits) | the bits of general register row `row`, the width its numbers are exact at, none for a row of any other kind or one holding more than one value |
| [`taint_row`](#taint_row) | register row `row` and every row overlapping it made secret in `p`, but one reading zero |
| [`lane_bits`](#lane_bits) | the bits register row `at` covers where the walk may hold it per byte: a general register of storage of its own, at one place, one piece of a whole number of bytes the context fixes at a fixed whole byte of its bank within its first 64 bits, 0 for any other |
| [`index_banks`](#index_banks) | the banks of general registers the walk holds per byte into `w.banks`, each row's lane into `w.lanes`: a bank is the rows sharing storage with one at its start that every one of them lies within, each a row `lane_bits` admits |
| [`low_bits`](#low_bits) | the low `n` bits set, every bit for 64 or more |
| [`bank_of`](#bank_of) | the bank register row `row` is part of, NO_BANK for one the walk holds whole |
| [`row_bytes`](#row_bytes) | the bytes of its bank register row `row` covers, which the walk holds per byte |
| [`secret_bytes`](#secret_bytes) | the bytes of register row `row` that may hold a secret under `p`, bit k its k-th from its least significant: none for an untainted row, every one of a tainted row the walk holds whole or none of whose bytes its bank holds secret |
| [`bank_bytes`](#bank_bytes) | the bytes of bank `slot` that may hold a secret under `p`, each row's as `secret_bytes` reads it |
| [`set_bank`](#set_bank) | bank `slot` holding a secret in `p` exactly in the bytes `mask` names, each of its rows tainted where one of its bytes is |
| [`set_row`](#set_row) | register row `row` holding a secret in `p` in the bytes `mask` names, bit k its k-th, the rest of it as `keep` says: public where false, as it was where true, and the rest of its bank as it was |
| [`lane_source`](#lane_source) | the register row source `src` names under `ins`'s operand values, none where it names none or a register the walk does not hold per byte |
| [`relation_row`](#relation_row) | the register row relation `rel` of `ins` writes, none where it names none |
| [`entry_based`](#entry_based) | whether extent `e` names no entry, or a function's own with neither a base nor a symbol |
| [`shares`](#shares) | whether rows `x` and `y` share storage |
| [`row_or_none`](#row_or_none) | the row of register `reg`, effect.NO_ROW for none |

---

## Functions

### row_index

```mach
pub fun row_index(w: *Walk, reg: masc.core.register.Id) opt[u32]
```

the row of register `reg` in the set's file, none for register.NONE or a register the file has no row of

### tainted

```mach
pub fun tainted(w: *Walk, p: *Point, reg: masc.core.register.Id) bool
```

whether register `reg` may hold a secret under `p`: its row, or any member of a tuple

### secret_row

```mach
pub fun secret_row(w: *Walk, p: *Point, at: u32) bool
```

whether row `at` may hold a secret under `p`: its own bit, or a tuple's members'

### stored

```mach
pub fun stored(w: *Walk, at: u32) bool
```

whether row `at` holds storage the walk keeps secrecy of: neither reading zero nor a tuple, whose members hold its

### stack_row

```mach
pub fun stack_row(file: *masc.core.register.File, code: *Code, ctx: *masc.core.state.Context) u32
```

the stack pointer's row: the register the canonical frame address of the first architecture of the code's set the
context enters is stated from, effect.NO_ROW when none has call frames

### arch_of

```mach
pub fun arch_of(code: *Code, ctx: *masc.core.state.Context) *mink.catalog.arch.Arch
```

the architecture of the code's set the context enters, its first, nil for none

### wide

```mach
pub fun wide(w: *Walk, row: u32) bool
```

whether register row `row` holds storage of its own as wide as the stack pointer's, so the value it holds may be a
known offset from it

### rebase

```mach
pub fun rebase(w: *Walk, p: *Point, row: u32, offset: i64, length: u64) Held
```

the extent of `length` bytes at `offset` off the value register row `row` holds under `p`: off the stack pointer's
value on entry when the walk knows the row's offset from it, else off that version of the row's value

### value_of

```mach
pub fun value_of(w: *Walk, p: *Point, row: u32) Frame
```

the value register row `row` holds under `p`: a register reading zero holds the number 0, and one the walk knows no
offset of is its own version's value at offset 0

### realigned

```mach
pub fun realigned(w: *Walk, p: *Point, ins: *masc.codec.Decoded, rel: *masc.core.effect.Relation, b: masc.core.effect.Bytes) err[std.allocator.Error]
```

the aligned origin `ins` leaves in the register relation `rel` writes, its bytes `b`, into `w.moved`: a bitwise and, as wide as the
stack pointer, of a register holding the stack pointer's value on entry plus the aligned origin's offset by minus its
alignment, an immediate or a register holding that number, which rounds that value down to a multiple of the
alignment. any other relation stating bytes moves no value

### copied_row

```mach
pub fun copied_row(w: *Walk, p: *Point, ins: *masc.codec.Decoded, rel: *masc.core.effect.Relation) opt[u32]
```

the row of the register whose whole value relation `rel` of `ins`, stating bytes, copies under `p`: the one register a
bitwise or, or exclusive or, reads beside another holding the number 0, as aarch64's `mov x19, x8`, an `orr` with xzr.
none where the relation does not hold, the copied register is shifted, or either end is narrower than the stack pointer

### self_constant

```mach
pub fun self_constant(w: *Walk, ins: *masc.codec.Decoded, rel: *masc.core.effect.Relation) res[bool, std.allocator.Error]
```

the register a relation `rel` of `ins` writes into `w.derived` as public where it writes a constant independent of
what it reads because `from` and `with` name the same register, as `pxor x, x`, `sub r, r` or `pcmpeqd x, x`

### derive

```mach
pub fun derive(w: *Walk, row: u32, secret: bool) err[std.allocator.Error]
```

row `row` into `w.derived` as written from inputs of which any is secret when `secret` is, one a relation and the
stack's delta both write taking either's

### written_secret

```mach
pub fun written_secret(w: *Walk, row: u32, value: bool) bool
```

whether register row `row` the instruction walked writes takes secrecy of its own: its inputs' where `w.derived`
holds it, else `value`, whether anything the instruction reads is secret

### operand_secret

```mach
pub fun operand_secret(w: *Walk, p: *Point, ins: *masc.codec.Decoded, op: u8, cfg: masc.core.config.Configured, into: *u64) bool
```

whether a register value of operand `op` is secret under `p`, its rows marked in `into`: a register, every member of
a list, and a memory value's address registers, which are marked but are no data of the operand

### names_secret

```mach
pub fun names_secret(w: *Walk, p: *Point, ins: *masc.codec.Decoded, op: u8) bool
```

whether some register of operand `op`'s value is secret under `p`, its address registers included

### popped_secret

```mach
pub fun popped_secret(p: *Point, pop: u8) bool
```

whether the value the instruction pops at depth `pop` less one may hold a secret under `p`, which holds the
instruction's pops on top of its stack. none for 0, and the ordered read holds every depth to what the instruction pops

### number_bits

```mach
pub fun number_bits(w: *Walk, row: u32) opt[u64]
```

the bits of general register row `row`, the width its numbers are exact at, none for a row of any other kind or one
holding more than one value. a width scaled by a quantity the context fixes, as riscv's xlen, is that width

### taint_row

```mach
pub fun taint_row(w: *Walk, p: *Point, row: u32) err[std.allocator.Error]
```

register row `row` and every row overlapping it made secret in `p`, but one reading zero

### lane_bits

```mach
pub fun lane_bits(w: *Walk, at: u32) u64
```

the bits register row `at` covers where the walk may hold it per byte: a general register of storage of its own, at
one place, one piece of a whole number of bytes the context fixes at a fixed whole byte of its bank within its first
64 bits, 0 for any other

### index_banks

```mach
pub fun index_banks(w: *Walk) err[std.allocator.Error]
```

the banks of general registers the walk holds per byte into `w.banks`, each row's lane into `w.lanes`: a bank is the
rows sharing storage with one at its start that every one of them lies within, each a row `lane_bits` admits. a tuple
holding it, as x86's rdx:rax, holds no storage of its own and is no row of the bank

### low_bits

```mach
pub fun low_bits(n: u64) u64
```

the low `n` bits set, every bit for 64 or more

### bank_of

```mach
pub fun bank_of(w: *Walk, row: u32) u32
```

the bank register row `row` is part of, NO_BANK for one the walk holds whole

### row_bytes

```mach
pub fun row_bytes(w: *Walk, row: u32) u64
```

the bytes of its bank register row `row` covers, which the walk holds per byte

### secret_bytes

```mach
pub fun secret_bytes(w: *Walk, p: *Point, row: u32) u64
```

the bytes of register row `row` that may hold a secret under `p`, bit k its k-th from its least significant: none
for an untainted row, every one of a tainted row the walk holds whole or none of whose bytes its bank holds secret

### bank_bytes

```mach
pub fun bank_bytes(w: *Walk, p: *Point, slot: u32) u64
```

the bytes of bank `slot` that may hold a secret under `p`, each row's as `secret_bytes` reads it

### set_bank

```mach
pub fun set_bank(w: *Walk, p: *Point, slot: u32, mask: u64)
```

bank `slot` holding a secret in `p` exactly in the bytes `mask` names, each of its rows tainted where one of its bytes is

### set_row

```mach
pub fun set_row(w: *Walk, p: *Point, row: u32, mask: u64, keep: bool)
```

register row `row` holding a secret in `p` in the bytes `mask` names, bit k its k-th, the rest of it as `keep` says:
public where false, as it was where true, and the rest of its bank as it was. a row the walk holds whole is tainted
where any byte is, kept tainted where `keep` is and it was

### lane_source

```mach
pub fun lane_source(w: *Walk, ins: *masc.codec.Decoded, src: masc.core.effect.Source) opt[u32]
```

the register row source `src` names under `ins`'s operand values, none where it names none or a register the walk
does not hold per byte

### relation_row

```mach
pub fun relation_row(w: *Walk, ins: *masc.codec.Decoded, rel: *masc.core.effect.Relation) opt[u32]
```

the register row relation `rel` of `ins` writes, none where it names none

### entry_based

```mach
pub fun entry_based(w: *Walk, e: *Extent) bool
```

whether extent `e` names no entry, or a function's own with neither a base nor a symbol

### shares

```mach
pub fun shares(w: *Walk, x: u32, y: u32) res[bool, std.allocator.Error]
```

whether rows `x` and `y` share storage

### row_or_none

```mach
pub fun row_or_none(w: *Walk, reg: masc.core.register.Id) u32
```

the row of register `reg`, effect.NO_ROW for none

