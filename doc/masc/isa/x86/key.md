[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **key**

# masc.isa.x86.key

the readers of the x86 decode dispatch keys

the match space is one word of what tells x86 rows apart: the code width,
the encoding space and opcode map, the opcode byte, whether ModRM names a
register, ModRM.reg and ModRM.rm, the prefixes a row's operand size, rex2
admission and mandatory prefix read, f0 and 67, the vector length, evex.b,
the rex bits of a register the opcode holds, and the evex payload apx's
conditional and flagless forms read. its keys, their order and their bits are the keys
topic of gen's x86 overlay (gen/data/x86/keys.txt), which the generator
writes as gen_key, each key read here by the reader of its name. a reader
reads its field from the stream under the context, through the prefix scan
the kinds read (masc.isa.x86.field.scan), so a byte is a prefix or an opcode
exactly as the code width makes it: 0x40 is inc eax's opcode at width 32
and a rex prefix at width 64. a vex or evex prefix's pp and w are read as
the legacy prefixes they stand for, 66, f3 and f2, and rex.w.

Source: [`src/isa/x86/key.mach`](../../../../src/isa/x86/key.mach)

Uses types from [`masc.core.field`](../../core/field.md), [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`mode_of`](#mode_of) | the code width as the mode key holds it: 0 for 16, 1 for 32 and 2 for 64 bits |
| [`map`](#map) | the encoding space times 32 plus the opcode map, as vex's five bits of map reach 31, 3dnow's 0f 0f map 15 of the legacy space |
| [`opcode`](#opcode) | the opcode byte, or 3dnow's after ModRM, its SIB byte and displacement |
| [`mode`](#mode) | the code width |
| [`direct`](#direct) | 1 when ModRM.mod is 3 |
| [`reg`](#reg) | ModRM.reg |
| [`osz`](#osz) | 1 when a 66 prefix is there, or a vex or evex pp of 01 |
| [`w`](#w) | the W bit of a rex, rex2, vex or evex prefix, 0 for none |
| [`rex2`](#rex2) | 1 when a rex2 prefix is there |
| [`rep`](#rep) | the last of f2 and f3, or the one a vex or evex pp of 11 or 10 stands for: 2 for f2, 3 for f3, 0 for neither |
| [`lock`](#lock) | 1 when f0 is there |
| [`asz`](#asz) | 1 when 67 is there |
| [`vl`](#vl) | vex.l, xop.l or evex.l'l, 0 for a legacy instruction |
| [`b`](#b) | evex.b, 0 outside the evex space |
| [`rm`](#rm) | ModRM.rm |
| [`rexb`](#rexb) | rex.b or rex2.b3, plus 2 for rex2.b4, 0 with neither prefix |
| [`aaa`](#aaa) | evex.aaa, 0 outside the evex space |
| [`v4`](#v4) | evex.v' as the bits hold it, uninverted, 0 outside the evex space |

---

## Functions

### mode_of

```mach
pub fun mode_of(w: u8) u64
```

the code width as the mode key holds it: 0 for 16, 1 for 32 and 2 for 64 bits

### map

```mach
pub fun map(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

the encoding space times 32 plus the opcode map, as vex's five bits of map reach 31, 3dnow's 0f 0f map 15 of the legacy
space

### opcode

```mach
pub fun opcode(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

the opcode byte, or 3dnow's after ModRM, its SIB byte and displacement

### mode

```mach
pub fun mode(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

the code width

### direct

```mach
pub fun direct(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

1 when ModRM.mod is 3

### reg

```mach
pub fun reg(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

ModRM.reg

### osz

```mach
pub fun osz(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

1 when a 66 prefix is there, or a vex or evex pp of 01

### w

```mach
pub fun w(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

the W bit of a rex, rex2, vex or evex prefix, 0 for none

### rex2

```mach
pub fun rex2(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

1 when a rex2 prefix is there

### rep

```mach
pub fun rep(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

the last of f2 and f3, or the one a vex or evex pp of 11 or 10 stands for: 2 for f2, 3 for f3, 0 for neither

### lock

```mach
pub fun lock(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

1 when f0 is there

### asz

```mach
pub fun asz(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

1 when 67 is there

### vl

```mach
pub fun vl(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

vex.l, xop.l or evex.l'l, 0 for a legacy instruction

### b

```mach
pub fun b(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

evex.b, 0 outside the evex space

### rm

```mach
pub fun rm(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

ModRM.rm

### rexb

```mach
pub fun rexb(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

rex.b or rex2.b3, plus 2 for rex2.b4, 0 with neither prefix

### aaa

```mach
pub fun aaa(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

evex.aaa, 0 outside the evex space

### v4

```mach
pub fun v4(ctx: *masc.core.state.Context, s: *masc.core.field.Stream, at: usize) res[u64, masc.core.field.Refusal]
```

evex.v' as the bits hold it, uninverted, 0 outside the evex space

