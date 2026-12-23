[masc](../README.md) / [disasm](README.md) / **data**

# masc.disasm.data

the data of a section under disassembly: its data directives, fills and realigned padding

Source: [`src/disasm/data.mach`](../../../src/disasm/data.mach)

| Functions | |
| :--- | :--- |
| [`instructed`](#instructed) | the code from `at` to `end` of `data`, which no relocation lies in, written by the dialect's instruction directive in its raw form of that length, as aarch64's `.inst 0x5e282a30`, so it reads back as an instruction and not as data, which a format whose mapping symbols mark data in code would then mark |
| [`undecoded`](#undecoded) | the instruction decoded at `at` into the first step, which no statement reads back to and no relocation lies in, written as one-byte data to `stop`, its decoded spelling after it as a comment where the dialect has one, so the bytes read back alike and the text still says what they are |
| [`next_site`](#next_site) | the offset of the relocation at the cursor in `section`, `none` when it has no more |
| [`data_run`](#data_run) | data from `at` up to `end`, a datum at each relocation, which may run on to `limit`, answering how many bytes it took |
| [`realign`](#realign) | the realigned padding the marker at the cursor states, as the alignment that writes it under the scope being tried, answering its size, 0 when it is not that scope's fill |
| [`realigns`](#realigns) | whether the relocation at the cursor is the set's realign marker at `at` |

---

## Functions

### instructed

```mach
pub fun instructed(d: *Disasm, data: *u8, at: u64, end: u64) bool
```

the code from `at` to `end` of `data`, which no relocation lies in, written by the dialect's instruction directive in
its raw form of that length, as aarch64's `.inst 0x5e282a30`, so it reads back as an instruction and not as data,
which a format whose mapping symbols mark data in code would then mark. false, writing nothing, where the dialect has
no such form or the form does not encode back to the bytes

### undecoded

```mach
pub fun undecoded(d: *Disasm, section: u32, data: *u8, at: u64, stop: u64) err[mink.base.fail.Fail]
```

the instruction decoded at `at` into the first step, which no statement reads back to and no relocation lies in,
written as one-byte data to `stop`, its decoded spelling after it as a comment where the dialect has one, so the
bytes read back alike and the text still says what they are

### next_site

```mach
pub fun next_site(d: *Disasm, section: u32, none: u64) u64
```

the offset of the relocation at the cursor in `section`, `none` when it has no more

### data_run

```mach
pub fun data_run(d: *Disasm, section: u32, data: *u8, at: u64, end: u64, limit: u64) res[u64, mink.base.fail.Fail]
```

data from `at` up to `end`, a datum at each relocation, which may run on to `limit`, answering how many bytes it took

### realign

```mach
pub fun realign(d: *Disasm, data: *u8, at: u64, limit: u64) res[u64, mink.base.fail.Fail]
```

the realigned padding the marker at the cursor states, as the alignment that writes it under the scope being tried,
answering its size, 0 when it is not that scope's fill

### realigns

```mach
pub fun realigns(d: *Disasm, section: u32, at: u64) bool
```

whether the relocation at the cursor is the set's realign marker at `at`

