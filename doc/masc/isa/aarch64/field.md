[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **field**

# masc.isa.aarch64.field

the aarch64 field kinds and the field table the generated rows encode by

every a64 instruction is one 32-bit little-endian unit, and almost every field
of it is a slice of an operand's number: a split or scaled immediate is pieces
of one encoded number with its zero low bits stated as the immediate's scale,
a register is five bits of its number, and a condition, shift, extend,
arrangement size or tile direction is bits holding an enumerant's value. those
go through the word kind, the core's unit with the bits a symbol's fixup kind
fixes beyond its field. a kind exists only where slices cannot express the
encoding:
  bitmask  the N:immr:imms logical immediate, a rotated run of ones repeated
           across the register, which no slice of the value's bits encodes
  float8   fmov's 8-bit floating-point immediate, VFPExpandImm
  multiple an odd multiple of a number of its bits, as ld3's `#-24, mul vl`
  bytemask movi's 64-bit immediate, each byte all ones or all zeros by one
           bit of a:b:c:d:e:f:g:h

sources, read as published:
  Arm Architecture Reference Manual for A-profile, machine-readable instruction model, AARCHMRS
    AARCHMRS_OPENSOURCE_A_profile_FAT-2026-03 (git.kernel.org/pub/scm/linux/kernel/git/maz/AARCHMRS.git
    47b5446cf08ef6a46c86147c7deb0d56caf99d93), Instructions.json: the encodings the kinds read, and the shared
    pseudocode DecodeBitMasks, which `decode_bitmask` follows

the sve and sme immediates particular to one instruction family, the predicate qualifiers `/z` and
`/m` and the sme2 multi-vector groups are each a row's slices of the catalog that states it

Source: [`src/isa/aarch64/field.mach`](../../../../src/isa/aarch64/field.mach)

Uses types from [`masc.core.field`](../../core/field.md).

| Functions | |
| :--- | :--- |
| [`replicate`](#replicate) | `value`'s low `width` bits repeated across `domain` bits, both powers of two |
| [`encode_bitmask`](#encode_bitmask) | the N:immr:imms code of the `domain`-bit value, `domain` 32 or 64: an element of 2 to `domain` bits that is a run of ones rotated right by immr, repeated across the value |
| [`decode_bitmask`](#decode_bitmask) | the `domain`-bit value the 13-bit N:immr:imms `code` encodes, as DecodeBitMasks gives it |
| [`encode_float8`](#encode_float8) | the 8-bit immediate a:b:c:d:e:f:g:h of the `width`-bit float `v`, as VFPExpandImm reads it back: the sign a, an exponent of NOT(b), b repeated and c:d, and a fraction of e:f:g:h and zeros |
| [`decode_float8`](#decode_float8) | the `width`-bit float the 8-bit immediate `imm8` expands to, VFPExpandImm |
| [`encode_bytemask`](#encode_bytemask) | the 8 bits of `v`, a bit per byte, each byte of `v` all ones or all zeros, none where one is neither |
| [`decode_bytemask`](#decode_bytemask) | the 64 bits whose byte i is all ones where bit i of `code` is set, AdvSIMDExpandImm's op 1 cmode 1110 |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNIT_KIND` | `u16` | `0` |  |
| `BITMASK_KIND` | `u16` | `1` |  |
| `FLOAT8_KIND` | `u16` | `2` |  |
| `MULTIPLE_KIND` | `u16` | `3` |  |
| `BYTEMASK_KIND` | `u16` | `4` |  |
| `NO_BITMASK` | `str` | `"value is not a bitmask immediate"` |  |
| `RESERVED` | `str` | `"reserved bitmask immediate encoding"` |  |
| `WIDER` | `str` | `"bitmask immediate repeats wider than the operand's element"` |  |
| `NARROWER` | `str` | `"bitmask immediate repeats at an element size its row does not encode"` |  |
| `BITMASK` | `masc.core.field.Kind` | `field.Kind{...}` | the logical immediate: the field operand's value as its N:immr:imms code, the rest of the unit fixed bits and slices |
| `NO_FLOAT8` | `str` | `"value is not a floating-point number of an 8-bit immediate"` |  |
| `FLOAT8` | `masc.core.field.Kind` | `field.Kind{...}` | fmov's floating-point immediate: the field operand's value, a float of the param's width, as the 8-bit immediate its slices place |
| `NOT_MULTIPLE` | `str` | `"value is not a multiple of its field's multiplier within its bits"` |  |
| `MULTIPLE` | `masc.core.field.Kind` | `field.Kind{...}` | an immediate an odd number times a number of its bits, as ld3's `#-24, mul vl` three times imm4: the field operand's encoded number divided by the multiplier its slices place |
| `NO_BYTEMASK` | `str` | `"value is not bytes each all ones or all zeros"` |  |
| `BYTEMASK` | `masc.core.field.Kind` | `field.Kind{...}` | movi's 64-bit immediate: the field operand's value, a byte per bit of the 8-bit immediate its slices place |
| `WIDE_GROUP` | `str` | `"move wide group past the register's width, or under another shift than its own"` |  |
| `WORD` | `masc.core.field.Kind` | `field.Kind{...}` | the core's unit, its fixed bits and slices, with the bits a symbol's fixup kind fixes beyond its field, which decode reads back as the slices they are |
| `TABLE` | `masc.core.field.Table` | `field.Table{...}` | the aarch64 field table, its units little-endian |

## Functions

### replicate

```mach
pub fun replicate(value: u64, width: u32, domain: u32) u64
```

`value`'s low `width` bits repeated across `domain` bits, both powers of two

### encode_bitmask

```mach
pub fun encode_bitmask(value: u64, domain: u32) opt[u64]
```

the N:immr:imms code of the `domain`-bit value, `domain` 32 or 64: an element of 2 to `domain` bits
that is a run of ones rotated right by immr, repeated across the value

| Parameter | |
| :--- | :--- |
| **returns** | the 13-bit code, N in bit 12, immr in bits 6 to 11 and imms in bits 0 to 5, or none for a value no element repeats to, which every value of all zeros or all ones is |

### decode_bitmask

```mach
pub fun decode_bitmask(code: u64, domain: u32) opt[u64]
```

the `domain`-bit value the 13-bit N:immr:imms `code` encodes, as DecodeBitMasks gives it

| Parameter | |
| :--- | :--- |
| **returns** | the value, or none for an encoding the architecture reserves: no element size, an element wider than `domain`, or an element of all ones |

### encode_float8

```mach
pub fun encode_float8(v: u64, width: u32) opt[u64]
```

the 8-bit immediate a:b:c:d:e:f:g:h of the `width`-bit float `v`, as VFPExpandImm reads it back: the sign a, an
exponent of NOT(b), b repeated and c:d, and a fraction of e:f:g:h and zeros. none for a value it cannot hold

### decode_float8

```mach
pub fun decode_float8(imm8: u64, width: u32) u64
```

the `width`-bit float the 8-bit immediate `imm8` expands to, VFPExpandImm

### encode_bytemask

```mach
pub fun encode_bytemask(v: u64) opt[u64]
```

the 8 bits of `v`, a bit per byte, each byte of `v` all ones or all zeros, none where one is neither

### decode_bytemask

```mach
pub fun decode_bytemask(code: u64) u64
```

the 64 bits whose byte i is all ones where bit i of `code` is set, AdvSIMDExpandImm's op 1 cmode 1110

