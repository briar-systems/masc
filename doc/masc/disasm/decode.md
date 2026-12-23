[masc](../README.md) / [disasm](README.md) / **decode**

# masc.disasm.decode

Source: [`src/disasm/decode.mach`](../../../src/disasm/decode.mach)

Uses types from [`masc.core.fixup`](../core/fixup.md), [`masc.core.operand`](../core/operand.md).

| Functions | |
| :--- | :--- |
| [`decode_step`](#decode_step) | step `i` decoded at `at` of the `len` bytes at `data`, ending by `limit`, a store that failed to grow noted |
| [`unaligned`](#unaligned) | how many bytes `at` lies before the next place an instruction of the set may start, 0 at one: a place off the unit every instruction keeps (`fill.Fill.unit`), which only a label or a relocation inside an encoding leaves the code at |
| [`sites_before`](#sites_before) | the end of the relocations from the cursor that lie before `end` |
| [`span_at`](#span_at) | the span the relocations among `first` to `end` at `at` state, none when none of them covers more than its own |
| [`statement`](#statement) | the statement at `at` printed, answering how many bytes it takes, 0 when none reads back to them |
| [`local_label_at`](#local_label_at) | the first label at `offset` of section `section` that names a place no other object may preempt, an object's local symbol or an anchor, a binary search of the labels in place order |
| [`target_of`](#target_of) | the place a relative operand `desc` of an instruction of `len` bytes at `at` reaches by `offset`, from its start or its end as the operand measures it, none before the section's start |

---

## Functions

### decode_step

```mach
pub fun decode_step(d: *Disasm, i: u32, data: *u8, len: usize, at: u64, limit: u64) bool
```

step `i` decoded at `at` of the `len` bytes at `data`, ending by `limit`, a store that failed to grow noted

### unaligned

```mach
pub fun unaligned(d: *Disasm, at: u64) u64
```

how many bytes `at` lies before the next place an instruction of the set may start, 0 at one: a place off the unit
every instruction keeps (`fill.Fill.unit`), which only a label or a relocation inside an encoding leaves the code at

### sites_before

```mach
pub fun sites_before(d: *Disasm, section: u32, end: u64) usize
```

the end of the relocations from the cursor that lie before `end`

### span_at

```mach
pub fun span_at(d: *Disasm, at: u64, first: usize, end: usize) opt[*masc.core.fixup.Span]
```

the span the relocations among `first` to `end` at `at` state, none when none of them covers more than its own

### statement

```mach
pub fun statement(d: *Disasm, section: u32, data: *u8, len: usize, at: u64, limit: u64) res[u64, mink.base.fail.Fail]
```

the statement at `at` printed, answering how many bytes it takes, 0 when none reads back to them

### local_label_at

```mach
pub fun local_label_at(d: *Disasm, section: u32, offset: u64) opt[u32]
```

the first label at `offset` of section `section` that names a place no other object may preempt, an object's local
symbol or an anchor, a binary search of the labels in place order

### target_of

```mach
pub fun target_of(at: u64, len: usize, desc: *masc.core.operand.Operand, offset: i64) opt[u64]
```

the place a relative operand `desc` of an instruction of `len` bytes at `at` reaches by `offset`, from its start or
its end as the operand measures it, none before the section's start

