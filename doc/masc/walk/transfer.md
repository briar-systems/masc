[masc](../README.md) / [walk](README.md) / **transfer**

# masc.walk.transfer

the effect of one instruction on the state at its point

Source: [`src/walk/transfer.mach`](../../../src/walk/transfer.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`apply`](#apply) | what `ins` leaves secret, applied to `p` from what it reads under `r`, the state its before-side declassify points lift or `p` itself: its writes take whether anything it reads is secret, but a register `moves` derives, which takes its inputs', in every row overlapping a register written, a row the write leaves part of keeping that part's old secret, and its stores hold the extent they write |
| [`kept_only`](#kept_only) | the flags of word `k` of the rows an instruction reads only as flags some operand values leave as they were, as an x86 shift by a zero count leaves every flag: such a read reaches the flag's own write alone, which keeps its old secret as it is not killed, and no other value the instruction writes |
| [`unaccrued`](#unaccrued) | rows `bits` of word `k` but those an instruction adds its flags to, as an fp status register, and writes (`written`, its written rows of word `k`): such a read reaches the row's own write alone, which keeps its old secret as an accrual does not kill it, and no other value it writes |

---

## Functions

### apply

```mach
pub fun apply(w: *Walk, p: *Point, r: *Point, at: usize, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, value: bool, model: *Call, joined: bool, followed: bool) err[std.allocator.Error]
```

what `ins` leaves secret, applied to `p` from what it reads under `r`, the state its before-side declassify points lift
or `p` itself: its writes take whether anything it reads is secret, but a register `moves`
derives, which takes its inputs', in every row overlapping a register written, a row the write leaves part of keeping
that part's old secret, and its stores hold the extent they write. a store through a memory operand whose data is
several register operands of one width that together cover its extent, as aarch64 stp, writes them in operand order
at ascending addresses, so each part takes its own register's secret (`Parts`), and a load of the same shape leaves
each register what its own part holds. a register written holds no known offset from the
stack pointer after it but where `moves` gives one. a call, whose callee the walk does not read, leaves every register
and every address secret when anything is, and no register of a known offset, unless `model` states its callee, as
`modeled` applies with `joined` its join and `followed` whether its results follow arguments holding no secret. a
tail call through a model leaves what its callee does, so its results are the callee's when the walk holds them

### kept_only

```mach
pub fun kept_only(fp: *masc.core.footprint.Footprint, k: usize) u64
```

the flags of word `k` of the rows an instruction reads only as flags some operand values leave as they were, as an
x86 shift by a zero count leaves every flag: such a read reaches the flag's own write alone, which keeps its old
secret as it is not killed, and no other value the instruction writes

### unaccrued

```mach
pub fun unaccrued(w: *Walk, bits: u64, k: usize, written: u64) u64
```

rows `bits` of word `k` but those an instruction adds its flags to, as an fp status register, and writes (`written`,
its written rows of word `k`): such a read reaches the row's own write alone, which keeps its old secret as an
accrual does not kill it, and no other value it writes. a read of one the instruction does not write, as `frflags`
or `mrs fpsr`, hands what it holds on and stays a read

