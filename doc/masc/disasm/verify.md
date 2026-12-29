[masc](../README.md) / [disasm](README.md) / **verify**

# masc.disasm.verify

the check that each statement of a disassembly encodes back to the bytes and relocations it was read from

Source: [`src/disasm/verify.mach`](../../../src/disasm/verify.mach)

Uses types from [`masc.core.field`](../core/field.md), [`masc.core.inst`](../core/inst.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md).

| Functions | |
| :--- | :--- |
| [`encodes_as`](#encodes_as) | whether `ins` encodes to `bytes` and `fixups`, which hold `n` and `m` |
| [`note`](#note) | the handle `h` noted as one the statement names |
| [`own_place`](#own_place) | the place relocation `r` names in section `section`, none when it names a place of another section or, unless `preempted`, a symbol other objects may preempt |
| [`unfolded`](#unfolded) | refused when the reassembly would resolve relocation `r` at `site`, which the object keeps: the builder folds its kind held as value `v` of operand `desc`, nil for a datum, it names a place of its own section other objects cannot preempt, in the statement's own atom where the format cuts its files at their symbols, and no instruction the linker may resize lies between that place and the statement at `at`, as the builder measures it |
| [`apart`](#apart) | whether places `from` and `to` of section `section` lie in two atoms where the object's format cuts its files at their symbols, so the builder leaves the distance between them to the linker (`masc.build.layout.same_item`): an atom starts at each named symbol the object places but an alternate entry, and the places before every one are an atom of their own |
| [`pair_unfolded`](#pair_unfolded) | refused when the reassembly would resolve the difference relocations `add` and `sub` at `site`, which the object keeps: both name places of one section, in one atom where the format cuts its files at their symbols, and no instruction the linker may resize lies between them, as the builder folds `a - b`, but for a symbol other objects may preempt less the datum's own place |
| [`take`](#take) | each relocation of the decoded step `st` among `first` to `end` given to the operand whose field it patches, those the statement may leave to `.reloc` left |
| [`matches`](#matches) | whether the expansion `ex` encoded at `at` of section `section` as the builder writes it is the bytes of `data` up to `stop` and makes exactly the relocations among `first` to `end` |
| [`put_stated`](#put_stated) | the relocations the statement that read back leaves to `.reloc` written after it |
| [`stated_datum`](#stated_datum) | the relocation at the cursor, which no datum takes for `why`, stated by itself when the object's format names its kind, taking no bytes, else refused for `why` |
| [`reparse`](#reparse) | the text from `start` to the output's end parsed as the assembler parses a statement, into `ex`, its stores grown and the parse retried while they hold less than the statement takes, a store that failed to grow noted |
| [`put_aimed`](#put_aimed) | the expression naming `aimed` |

---

## Functions

### encodes_as

```mach
pub fun encodes_as(d: *Disasm, ins: *masc.core.inst.Inst, bytes: *u8, n: usize, fixups: *masc.core.field.Fixup, m: usize) bool
```

whether `ins` encodes to `bytes` and `fixups`, which hold `n` and `m`

### note

```mach
pub fun note(d: *Disasm, h: u32) bool
```

the handle `h` noted as one the statement names

### own_place

```mach
pub fun own_place(d: *Disasm, r: *mink.model.object.Reloc, section: u32, preempted: bool) opt[u64]
```

the place relocation `r` names in section `section`, none when it names a place of another section or, unless
`preempted`, a symbol other objects may preempt

### unfolded

```mach
pub fun unfolded(d: *Disasm, site: *Site, r: *mink.model.object.Reloc, desc: *masc.core.operand.Operand, v: *masc.core.operand.Value, at: u64) err[mink.base.fail.Fail]
```

refused when the reassembly would resolve relocation `r` at `site`, which the object keeps: the builder folds its kind
held as value `v` of operand `desc`, nil for a datum, it names a place of its own section other objects cannot preempt,
in the statement's own atom where the format cuts its files at their symbols, and no instruction the linker may resize
lies between that place and the statement at `at`, as the builder measures it. a text that kept it would need
the relocation stated by itself, which the dialect has no directive for

### apart

```mach
pub fun apart(d: *Disasm, section: u32, from: u64, to: u64) bool
```

whether places `from` and `to` of section `section` lie in two atoms where the object's format cuts its files at their
symbols, so the builder leaves the distance between them to the linker (`masc.build.layout.same_item`): an atom
starts at each named symbol the object places but an alternate entry, and the places before every one are an atom of their own

### pair_unfolded

```mach
pub fun pair_unfolded(d: *Disasm, site: *Site, add: *mink.model.object.Reloc, sub: *mink.model.object.Reloc) err[mink.base.fail.Fail]
```

refused when the reassembly would resolve the difference relocations `add` and `sub` at `site`, which the object
keeps: both name places of one section, in one atom where the format cuts its files at their symbols, and no
instruction the linker may resize lies between them, as the builder folds `a - b`, but for a symbol other objects may
preempt less the datum's own place

### take

```mach
pub fun take(d: *Disasm, st: *Step, first: usize, end: usize) res[bool, mink.base.fail.Fail]
```

each relocation of the decoded step `st` among `first` to `end` given to the operand whose field it patches, those
the statement may leave to `.reloc` left

### matches

```mach
pub fun matches(d: *Disasm, section: u32, ex: *masc.core.relax.Expansion, data: *u8, len: usize, at: u64, stop: u64, first: usize, end: usize) bool
```

whether the expansion `ex` encoded at `at` of section `section` as the builder writes it is the bytes of `data` up to
`stop` and makes exactly the relocations among `first` to `end`

### put_stated

```mach
pub fun put_stated(d: *Disasm) err[mink.base.fail.Fail]
```

the relocations the statement that read back leaves to `.reloc` written after it

### stated_datum

```mach
pub fun stated_datum(d: *Disasm, why: mink.base.fail.Fail) res[u64, mink.base.fail.Fail]
```

the relocation at the cursor, which no datum takes for `why`, stated by itself when the object's format names its
kind, taking no bytes, else refused for `why`

### reparse

```mach
pub fun reparse(d: *Disasm, start: usize, ex: *masc.core.relax.Expansion) bool
```

the text from `start` to the output's end parsed as the assembler parses a statement, into `ex`, its stores grown
and the parse retried while they hold less than the statement takes, a store that failed to grow noted

### put_aimed

```mach
pub fun put_aimed(d: *Disasm, aimed: Aimed)
```

the expression naming `aimed`

