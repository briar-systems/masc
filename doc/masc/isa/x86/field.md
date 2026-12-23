[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **field**

# masc.isa.x86.field

the x86 field kinds: legacy prefixes, rex, rex2, vex, evex and xop, the opcode, ModRM, SIB and displacement, absolute
addresses and string memory

an x86 instruction is a run of legacy prefixes, a rex or rex2 prefix in
64-bit code or a vex, evex or xop prefix, the opcode's escape bytes and its
opcode byte, a ModRM byte, SIB byte and displacement, and its immediates,
3dnow's opcode the byte after them.
every field of a row reads one opcode record (Opcode), which the generator
states once per row and the row's fields hold: its encoding space, map,
opcode byte, mandatory prefix, operand size, vector length, and the operands
in ModRM.reg and rm, in the opcode's low bits, in vvvv, the opmask, `{z}`
and the rounding, and the memory operand the prefixes apply to. the kinds
are:
  head    the legacy prefixes, rex, rex2, vex, evex or xop, the escape bytes and the opcode
  modrm   ModRM, SIB and the displacement of a register or memory operand, a vector index (VSIB) or an opcode
          extension in ModRM.rm, an evex disp8 scaled by its N
  moffs   the absolute address of the a0 to a3 moves, as wide as the address size
  string  a string instruction's memory, at the one register of the row's address size, which no byte encodes
immediates, relative targets, vex's /is4 register and 3dnow's opcode are the core's units.

what the prefixes mean is a function of the code width (the context's
width state), the row, the operands' values and the form, which the kinds
compute alike on encode and decode (needs, layout), so no fact passes
between fields. on decode each kind reads the prefixes it needs from the
instruction's start (scan), and a part of an operand is deposited by the
one kind that encodes it: ModRM's operands by modrm, with their rex bits,
and the opcode's register, vvvv's, the opmask, `{z}`, a broadcast and the
rounding by head. head completes the decode once every field is read,
writing the form bits of whatever the bytes chose that the zero form would
not: a prefix no operand needs, a payload bit no operand decides, a prefix
run that is not the canonical one, an ignored vector length, c4 where c5
would do, the evex space where the vex twin would do, the reg-from-rm
direction. the displacement's width, a needless SIB byte and an address size
override no register states are the address's kind's.

an instruction two spaces encode, as vaddps by vex and evex, is two rows,
and the one that gives way states the reach of its twin (Opcode.twin): it
refuses operands its twin holds unless the form names its space, so either
row takes exactly what the other leaves and no choice hangs on the order
rows are tried in.

sources, read as published:
  Intel SDM 325462-093US, Volume 2A, 2.1 to 2.2: the prefix groups, ModRM and SIB (Tables 2-1 to 2-3), rex
  Intel SDM 325462-093US, Volume 2A, 2.3 and 2.7: vex, evex, embedded rounding, broadcast and compressed disp8
  Intel SDM 325462-093US, Volume 2A, 2.3.12 and 2.7.9: VSIB, the vector index of a gather or scatter
  AMD APM 24594 Vol 3, 1.8 and Appendix A.3: the xop prefix and 3dnow's 0f 0f, its opcode after ModRM
  Intel APX 355828-009US, 3.1: the rex2 prefix, its payload and the maps it reaches, evex's extended registers, nd
                               and nf

Source: [`src/isa/x86/field.mach`](../../../../src/isa/x86/field.mach)

Uses types from [`masc.core.field`](../../core/field.md), [`masc.core.form`](../../core/form.md), [`masc.core.operand`](../../core/operand.md), [`masc.core.state`](../../core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Prefixes`](#prefixes) | `rec` | the prefixes of an instruction, as read from its start |
| [`Layout`](#layout) | `rec` | how a memory operand is laid out in ModRM, SIB and displacement |
| [`Needs`](#needs) | `rec` | what the operands of a row need of its prefixes in code of width `w` under form `f` |

| Functions | |
| :--- | :--- |
| [`width`](#width) | the code width of `ctx`: 16, 32 or 64 |
| [`address_size`](#address_size) | the address size of code of width `w` with an address-size override or without |
| [`overridden`](#overridden) | whether form `f` asks for an address-size override on an address no register states the size of |
| [`legacy`](#legacy) | whether `b` is a legacy prefix |
| [`scan`](#scan) | the prefixes of the instruction at `at` of `s` in code of width `w` |
| [`opcode_of`](#opcode_of) | `data`, the record a row holds for its fields, as the opcode record it is |
| [`vsib`](#vsib) | whether memory operand `m` is indexed by a vector register, VSIB's (Intel SDM 325462-093US Vol 2A 2.3.12) |
| [`scale_of`](#scale_of) | the power of two the disp8 of row `op` scales by, its broadcast element's when `broadcast`, else its tuple's: evex disp8*N, which no other space has |
| [`layout`](#layout-1) | the layout of memory operand `m` of row `op` holding `p` at address size `size` in code of width `w` under form `f`, a disp8 scaled by 2^`scale` |
| [`needs`](#needs-1) | the needs of the row `op` reads, holding the operand parts `parts` of `operands` |
| [`canonical`](#canonical) | the canonical prefix run of `n` into `out`: the segment, 67, 66, f0, then f2 or f3, and of a string's, f2 or f3, 67, the segment and 66, as `rep lodsw ax, word ptr fs:[esi]` is f3 67 64 66 ad |
| [`means`](#means) | whether the prefix run `run` of `count` bytes means what `n` needs of the row `op`, with rex.w or rex2.w set when `wide`: the prefixes the row reads are there as it needs them, and any other is one it ignores, as 66 beside rex.w |
| [`slots`](#slots) | the prefix run the form's slots hold into `out` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNIT_KIND` | `u16` | `0` | the kinds, by their index in TABLE |
| `HEAD_KIND` | `u16` | `1` |  |
| `MODRM_KIND` | `u16` | `2` |  |
| `MOFFS_KIND` | `u16` | `3` |  |
| `STRING_KIND` | `u16` | `4` |  |
| `HIGH_BYTE` | `str` | `"high byte register beside a rex prefix"` |  |
| `REX_WIDTH` | `str` | `"register or form needs a rex prefix, which only 64-bit code has"` |  |
| `REX2_MAP` | `str` | `"rex2 prefix reaches no map but 0 and 1"` |  |
| `REX2_ROW` | `str` | `"row admits no rex2 prefix"` |  |
| `REX_FORM` | `str` | `"form asks for a rex prefix where a register needs rex2"` |  |
| `PCREL_WIDTH` | `str` | `"rip-relative address outside 64-bit code"` |  |
| `ADDRESS` | `str` | `"address the code width's addressing cannot form"` |  |
| `DISPLACEMENT` | `str` | `"displacement out of the address size's range"` |  |
| `NO_SCALE` | `str` | `"scale given with no index"` |  |
| `RUN` | `str` | `"prefix run does not state the instruction's prefixes"` |  |
| `LONG_RUN` | `str` | `"prefix run longer than the form restates"` |  |
| `IGNORED_REX` | `str` | `"rex prefix the processor ignores"` |  |
| `LONG` | `str` | `"instruction longer than 15 bytes"` |  |
| `OTHER_ROW` | `str` | `"form selects another encoding of the instruction"` |  |
| `OVERRIDE` | `str` | `"address-size override the address's registers do not state"` |  |
| `LOCK` | `str` | `"lock prefix the row does not admit"` |  |
| `REFINED` | `str` | `"rex2 prefix with W set encodes another instruction"` |  |
| `NO_RECORD` | `str` | `"x86 field reads no opcode record"` |  |
| `RECORD` | `str` | `"x86 opcode record names an operand of the wrong shape, or a map, size or digit it cannot encode"` |  |
| `VEX_REACH` | `str` | `"register past 15, which a vex prefix cannot reach"` |  |
| `REACH_WIDTH` | `str` | `"register past 7, which only 64-bit code reaches"` |  |
| `UNMASKED` | `str` | `"zeroing masking with no mask"` |  |
| `VEX_PREFIX` | `str` | `"66, f0, f2 or f3 before a vex or evex prefix"` |  |
| `UNREAD_BITS` | `str` | `"vex or evex bits the row reads no operand from are set"` |  |
| `ZEROING_STORE` | `str` | `"zeroing masking on a store, whose destination is memory"` |  |
| `ROUNDING_MEMORY` | `str` | `"embedded rounding on a memory form, where evex.b is a broadcast"` |  |
| `BROADCAST_SPACE` | `str` | `"broadcast on a row of no evex encoding or no element"` |  |
| `NO_INDEX` | `str` | `"vector-indexed address with no index"` |  |
| `STRING_SIZE` | `str` | `"string memory of another address size than the row's"` |  |
| `UNPLACED` | `str` | `"specifier names a relocation the address cannot take"` |  |
| `REFINEMENT` | `str` | `"symbol states a kind the encoder writes in place of another, which it states instead"` |  |
| `MAX_LENGTH` | `usize` | `15` | the longest instruction |
| `SEGMENTS` | `[6]u8` | `[6]u8{...}` | the segment prefixes, by segment register number: es, cs, ss, ds, fs and gs |
| `B3` | `u8` | `0x01` | the rex and rex2 payload bits, in the rex2 payload's order, a rex prefix holding the low four |
| `X3` | `u8` | `0x02` |  |
| `R3` | `u8` | `0x04` |  |
| `W` | `u8` | `0x08` |  |
| `B4` | `u8` | `0x10` |  |
| `X4` | `u8` | `0x20` |  |
| `R4` | `u8` | `0x40` |  |
| `M0` | `u8` | `0x80` |  |
| `HEAD` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `MODRM` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `MOFFS` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `STRING` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `TABLE` | `masc.core.field.Table` | `field.Table{...}` | the x86 field table: units are little-endian |

## Types

### Prefixes

```mach
pub rec Prefixes {
    run:     [15]u8;
    count:   u8;
    segment: u8;
    osz:     bool;
    asz:     bool;
    lock:    bool;
    rep:     u8;
    rex:     bool;
    rex2:    bool;
    payload: u8;
    vex:     u8;
    bytes:   [3]u8;
    space:   Space;
    map:     u8;
    opcode:  usize;
    vvvv:    u8;
    length:  u8;
    pp:      u8;
    aaa:     u8;
    z:       bool;
    b:       bool;
}
```

the prefixes of an instruction, as read from its start

| Field | Type | |
| :--- | :--- | :--- |
| `run` | `[15]u8` | its legacy prefixes in order |
| `count` | `u8` | how many there are |
| `segment` | `u8` | the last segment prefix, 0 for none |
| `osz` | `bool` | whether it holds 66 |
| `asz` | `bool` | whether it holds 67 |
| `lock` | `bool` | whether it holds f0 |
| `rep` | `u8` | the last of f2 and f3, 0 for neither |
| `rex` | `bool` | whether it holds a rex prefix |
| `rex2` | `bool` | whether it holds a rex2 prefix |
| `payload` | `u8` | the rex prefix's low four bits or the rex2 payload, as B3 to M0 name them, or the same bits of a vex or evex prefix, uninverted: r, x, b and w, and evex's r', b4 and x4 |
| `vex` | `u8` | the vex, evex or xop prefix byte, c4, c5, 62 or 8f, 0 for none |
| `bytes` | `[3]u8` | its payload bytes |
| `space` | `Space` | the encoding space |
| `map` | `u8` | the opcode map, NOW_MAP for 3dnow's 0f 0f |
| `opcode` | `usize` | the offset of the opcode byte, or of 3dnow's second 0f, whose opcode follows ModRM and its displacement |
| `vvvv` | `u8` | the register number vex.vvvv, xop.vvvv, or evex.vvvv and v', hold, uninverted |
| `length` | `u8` | vex.l or evex.l'l |
| `pp` | `u8` | vex.pp or evex.pp |
| `aaa` | `u8` | evex.aaa |
| `z` | `bool` | evex.z |
| `b` | `bool` | evex.b |

### Layout

```mach
pub rec Layout {
    mod:   u8;
    rm:    u8;
    sib:   bool;
    scale: u8;
    disp:  u8;
    base:  bool;
    value: i64;
}
```

how a memory operand is laid out in ModRM, SIB and displacement

| Field | Type | |
| :--- | :--- | :--- |
| `mod` | `u8` | ModRM.mod |
| `rm` | `u8` | ModRM.rm |
| `sib` | `bool` | whether a SIB byte follows |
| `scale` | `u8` | the SIB byte, when one follows |
| `disp` | `u8` | the displacement's bytes: 0, 1, 2 or 4 |
| `base` | `bool` | whether the encoding consults rex.b, which a base in ModRM.rm or SIB.base does |
| `value` | `i64` | the displacement, as encoded, a disp8 scaled down by its N |

### Needs

```mach
pub rec Needs {
    o66:       bool;
    a67:       bool;
    segment:   u8;
    lock:      bool;
    rep:       u8;
    bits:      u8;
    decided:   u8;
    byte:      bool;
    high:      bool;
    naming:    u8;
    memory:    bool;
    segmented: bool;
    string:    bool;
    reach:     u8;
    vvvv:      u8;
    dfv:       u8;
    vhigh:     bool;
    aaa:       u8;
    zeroing:   bool;
    rounded:   bool;
    rounding:  u32;
    broadcast: bool;
    evex:      bool;
}
```

what the operands of a row need of its prefixes in code of width `w` under form `f`

| Field | Type | |
| :--- | :--- | :--- |
| `o66` | `bool` | 66 is written, for the operand size or as the mandatory prefix |
| `a67` | `bool` | 67 is written, for the address size |
| `segment` | `u8` | the segment prefix written, 0 for none |
| `lock` | `bool` | f0 is written |
| `rep` | `u8` | the mandatory f2 or f3, 0 for none |
| `bits` | `u8` | the payload bits the operands set |
| `decided` | `u8` | the payload bits the encoding consults, which a decode reads back as operands |
| `byte` | `bool` | spl, bpl, sil or dil is named, which a rex prefix tells from ah, ch, dh and bh |
| `high` | `bool` | ah, ch, dh or bh is named, which no rex or rex2 prefix admits |
| `naming` | `u8` | the operand that names it, which a refusal of the prefix names |
| `memory` | `bool` | the row has a memory operand the address-size prefix applies to |
| `segmented` | `bool` | that operand takes a segment, so a segment prefix applies to it |
| `string` | `bool` | that operand is a string's, at the one register of its address size |
| `reach` | `u8` | one past the highest register number a register field holds, 0 for none |
| `vvvv` | `u8` | the register number vex.vvvv, xop.vvvv or evex.vvvv and v' hold, 0 for none |
| `dfv` | `u8` | the default flags apx's ccmp and ctest hold in evex.vvvv, uninverted, 0 for none |
| `vhigh` | `bool` | a vector index's fifth bit, which evex.v' holds and a vex prefix cannot |
| `aaa` | `u8` | the opmask number evex.aaa holds, 0 for none |
| `zeroing` | `bool` | `{z}` is given |
| `rounded` | `bool` | embedded rounding or SAE is given |
| `rounding` | `u32` | which, as masc.isa.x86.opcode.RN_SAE to SAE number them |
| `broadcast` | `bool` | the memory operand broadcasts |
| `evex` | `bool` | a mask, zeroing, rounding or broadcast is given, which only an evex prefix holds |

## Functions

### width

```mach
pub fun width(ctx: *masc.core.state.Context) u8
```

the code width of `ctx`: 16, 32 or 64

### address_size

```mach
pub fun address_size(w: u8, overridden: bool) u8
```

the address size of code of width `w` with an address-size override or without

### overridden

```mach
pub fun overridden(f: masc.core.form.Form) bool
```

whether form `f` asks for an address-size override on an address no register states the size of

### legacy

```mach
pub fun legacy(b: u8) bool
```

whether `b` is a legacy prefix

### scan

```mach
pub fun scan(s: *masc.core.field.Stream, at: usize, w: u8) res[Prefixes, masc.core.field.Refusal]
```

the prefixes of the instruction at `at` of `s` in code of width `w`

| Parameter | |
| :--- | :--- |
| **returns** | the prefixes, or a refusal: the stream ends, the prefixes run past the longest instruction, or a rex prefix is one the processor ignores, followed by a legacy prefix, another rex or a rex2, vex, evex or xop prefix |

### opcode_of

```mach
pub fun opcode_of(data: ptr) *Opcode
```

`data`, the record a row holds for its fields, as the opcode record it is

### vsib

```mach
pub fun vsib(m: *masc.core.operand.Memory) bool
```

whether memory operand `m` is indexed by a vector register, VSIB's (Intel SDM 325462-093US Vol 2A 2.3.12)

### scale_of

```mach
pub fun scale_of(op: *Opcode, broadcast: bool) u8
```

the power of two the disp8 of row `op` scales by, its broadcast element's when `broadcast`, else its tuple's: evex
disp8*N, which no other space has

### layout

```mach
pub fun layout(w: u8, size: u8, op: *Opcode, m: *masc.core.operand.Memory, p: *masc.core.field.Parts, f: masc.core.form.Form, scale: u8) res[Layout, masc.core.field.Refusal]
```

the layout of memory operand `m` of row `op` holding `p` at address size `size` in code of width `w` under form `f`, a
disp8 scaled by 2^`scale`. a vector index and a row whose memory is SIB's (SIBMEM) take a SIB byte, which 16-bit
addressing has none of

### needs

```mach
pub fun needs(w: u8, op: *Opcode, operands: *masc.core.operand.Operand, parts: *masc.core.field.Parts, f: masc.core.form.Form) res[Needs, masc.core.field.Refusal]
```

the needs of the row `op` reads, holding the operand parts `parts` of `operands`

### canonical

```mach
pub fun canonical(n: *Needs, out: *u8) u8
```

the canonical prefix run of `n` into `out`: the segment, 67, 66, f0, then f2 or f3, and of a string's, f2 or f3, 67,
the segment and 66, as `rep lodsw ax, word ptr fs:[esi]` is f3 67 64 66 ad

| Parameter | |
| :--- | :--- |
| **returns** | its length |

### means

```mach
pub fun means(run: *u8, count: u8, n: *Needs, op: *Opcode, wide: bool) bool
```

whether the prefix run `run` of `count` bytes means what `n` needs of the row `op`, with rex.w or rex2.w set when
`wide`: the prefixes the row reads are there as it needs them, and any other is one it ignores, as 66 beside rex.w.
before a vex or evex prefix, whose pp holds 66, f2 and f3, none of 66, f0, f2 and f3 is admitted

### slots

```mach
pub fun slots(f: masc.core.form.Form, out: *u8) u8
```

the prefix run the form's slots hold into `out`

| Parameter | |
| :--- | :--- |
| **returns** | its length, 0 when the form holds none |

