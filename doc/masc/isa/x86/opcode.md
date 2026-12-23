[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **opcode**

# masc.isa.x86.opcode

the x86 opcode record every field of a row reads, and the rules a row's operand and address sizes admit prefixes by

a row states its opcode once (Opcode), and holds it for all its fields
(masc.core.field.Fields.data): its encoding space, map, opcode byte,
mandatory prefix, operand and address sizes, flags, the places of its
operands, the opcode extensions ModRM and apx's evex payload hold, and for a
vex, evex or xop row its vector length, its displacement scale and the twin
encoding of its instruction it gives way to. the kinds
(masc.isa.x86.field) encode and decode by it, and the generator states each
row's sizes and flags by the same rules (`admits`, `addressed`), held to
every configuration of the prefixes XED's patterns give the row, so the
rules a decoder reads prefixes by have one owner. the module reads no
generated table, so the generator builds on it before the tables it writes.

Source: [`src/isa/x86/opcode.mach`](../../../../src/isa/x86/opcode.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Space`](#space) | `def` | the encoding space of an opcode |
| [`Size`](#size) | `def` | the operand size a row encodes |
| [`Address`](#address) | `def` | the address size a row encodes, numbered as its operand size is |
| [`Simd`](#simd) | `def` | the mandatory prefix of an opcode, numbered as vex.pp numbers it |
| [`Flags`](#flags) | `def` | what else a row states of its encoding, as bits |
| [`Length`](#length) | `def` | the vector length of a vex or evex opcode, as vex.l and evex.l'l number it, or LIG where it is ignored, as of a scalar operation or a legacy row, written 0 |
| [`Opcode`](#opcode) | `rec` | what every field of one row reads: the facts of its opcode, stated once |

| Functions | |
| :--- | :--- |
| [`legacy_size`](#legacy_size) | the operand size the prefixes 66 (`osz`) and rex.w or rex2.w (`wide`) give legacy row `op` in code of width `w`: 66 is no fact of a row immune to it or whose mandatory prefix holds it, rex.w gives 64 bits in 64-bit code over 66, or 32 to a row that ignores it, as XED's IMMUNE_REXW(), and a row that defaults to 64 bits is 64 there without 66 |
| [`sized`](#sized) | whether the prefixes 66 (`osz`) and w (`wide`) in code of width `w` give the operand size row `op` encodes |
| [`admits`](#admits) | whether row `op` admits the prefixes 66 (`osz`), rex.w or rex2.w (`wide`) and a rex2 prefix (`rex2`) in code of width `w`: they give its operand size, and a rex2 prefix is one it takes, with W clear where W set is another instruction, and one it needs where it is part of its encoding |
| [`address_of`](#address_of) | the address size code of width `w` forms with an address-size override (`asz`) or without, as Address numbers it |
| [`addressed`](#addressed) | whether row `op` admits 67 (`asz`) in code of width `w`: any where it encodes no address size, else where the two give its own |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEGACY` | `Space` | `0` |  |
| `VEX` | `Space` | `1` |  |
| `EVEX` | `Space` | `2` |  |
| `XOP` | `Space` | `3` |  |
| `NOW_MAP` | `u8` | `15` | the opcode map of 3dnow's 0f 0f, whose opcode byte is the suffix after ModRM and its displacement (AMD APM 24594 Vol 3 Appendix A.3) |
| `APX_MAP` | `u8` | `4` | the map of the evex space whose pp of 01 is 66, the operand-size override of the legacy instructions apx promotes (Intel APX 355828-009US 3.1.4) |
| `NO_SIZE` | `Size` | `0` |  |
| `O16` | `Size` | `1` |  |
| `O32` | `Size` | `2` |  |
| `O64` | `Size` | `3` |  |
| `NO_ADDRESS` | `Address` | `0` |  |
| `A16` | `Address` | `1` |  |
| `A32` | `Address` | `2` |  |
| `A64` | `Address` | `3` |  |
| `NO_SIMD` | `Simd` | `0` |  |
| `P66` | `Simd` | `1` |  |
| `PF3` | `Simd` | `2` |  |
| `PF2` | `Simd` | `3` |  |
| `DEFAULT_64` | `Flags` | `0x1` |  |
| `IMMUNE_66` | `Flags` | `0x2` |  |
| `NO_REX2` | `Flags` | `0x4` |  |
| `REFINED_W` | `Flags` | `0x8` |  |
| `LOAD` | `Flags` | `0x10` |  |
| `STORE` | `Flags` | `0x20` |  |
| `LOCKED` | `Flags` | `0x40` |  |
| `W1` | `Flags` | `0x80` |  |
| `WIG` | `Flags` | `0x100` |  |
| `ND` | `Flags` | `0x200` |  |
| `NF` | `Flags` | `0x400` |  |
| `MANDATORY` | `Flags` | `0x800` |  |
| `SIBMEM` | `Flags` | `0x1000` |  |
| `REX2` | `Flags` | `0x2000` |  |
| `YIELDS` | `Flags` | `0x4000` |  |
| `NO_SCC` | `u8` | `0xFF` | the value of the condition field of a row of no condition |
| `L128` | `Length` | `0` |  |
| `L256` | `Length` | `1` |  |
| `L512` | `Length` | `2` |  |
| `LIG` | `Length` | `3` |  |
| `RN_SAE` | `u32` | `0` | the values of the enumerants of a rounding operand: the rounding control evex.l'l holds beside evex.b, or SAE, which suppresses exceptions and leaves the rounding as mxcsr states it |
| `RD_SAE` | `u32` | `1` |  |
| `RU_SAE` | `u32` | `2` |  |
| `RZ_SAE` | `u32` | `3` |  |
| `SAE` | `u32` | `4` |  |
| `ZEROING` | `u32` | `1` | the value of the enumerant of a zeroing operand, `{z}` |
| `NO_DIGIT` | `u8` | `0xFF` | the ModRM.reg value of an opcode extension, none for an opcode whose reg is an operand |

## Types

### Space

```mach
pub def Space: u8
```

the encoding space of an opcode

### Size

```mach
pub def Size: u8
```

the operand size a row encodes

| Field | Type | |
| :--- | :--- | :--- |
| `NO_SIZE` |  | none: a byte operation, or one whose operands no operand size changes, which ignores 66 and rex.w |
| `O16` |  | 16 bits, 66 in 32-bit and 64-bit code |
| `O32` |  | 32 bits, 66 in 16-bit code |
| `O64` |  | 64 bits, rex.w unless the row defaults to 64 bits |

### Address

```mach
pub def Address: u8
```

the address size a row encodes, numbered as its operand size is

| Field | Type | |
| :--- | :--- | :--- |
| `NO_ADDRESS` |  | none: the address size is the code width's or 67's, as its memory operand's registers state it |
| `A16` |  | 16 bits, 67 in 32-bit code |
| `A32` |  | 32 bits, 67 in 16-bit and 64-bit code |
| `A64` |  | 64 bits, 64-bit code without 67 |

### Simd

```mach
pub def Simd: u8
```

the mandatory prefix of an opcode, numbered as vex.pp numbers it

### Flags

```mach
pub def Flags: u16
```

what else a row states of its encoding, as bits

| Field | Type | |
| :--- | :--- | :--- |
| `DEFAULT_64` |  | its operand size is 64 bits in 64-bit code without rex.w, as push and pop, so rex.w is no fact of it there |
| `IMMUNE_66` |  | 66 does not change its operand size, as call and ret in 64-bit code (XED IMMUNE66_LOOP64), so 66 is no fact of it |
| `NO_REX2` |  | a rex2 prefix is not admitted, as XED's norex2_prefix states |
| `REFINED_W` |  | a rex2 prefix with W set encodes another instruction, as pushp of push (XED norexw_prefix under rex2) |
| `LOAD` |  | it is the reg-from-rm form of an instruction that has both directions, which {load} selects |
| `STORE` |  | it is the rm-from-reg form of an instruction that has both directions, which {store} selects |
| `YIELDS` |  | it gives way to any other row that reads its text: the direction of the two that decode states by its marker, the reg-from-rm form of a general register instruction, so add is 01 over 03, and the rm-from-reg form of any other, so movaps is 0f 28 over 0f 29, and a row the generator's yields topic names, as xchg's 87 /r to 90+r |
| `LOCKED` |  | f0 is part of its encoding |
| `W1` |  | w is set as part of the opcode, for a row of no operand size: rex.w, vex.w, evex.w or xop.w |
| `WIG` |  | w is ignored, written clear: of a row of no operand size, or of a legacy row whose rex.w gives 32 bits rather than 64, as in's and out's (XED IMMUNE_REXW). a row of no operand size and neither flag needs w clear |
| `ND` |  | evex.nd is set, in map 4: apx's new data destination, which vvvv names, push2's and pop2's pair, or setcc's zeroing of the rest of its register (Intel APX 355828-009US 3.1.3) |
| `NF` |  | evex.nf is set: apx's form that writes no flags, in map 4 and the promoted vex instructions of maps 2 and 3 |
| `MANDATORY` |  | 66 is part of the opcode where the row's mandatory prefix is 66, and refused where it is not, so it never changes the operand size, as XED's osz_refining_prefix and no_refining_prefix state |
| `SIBMEM` |  | its memory operand is encoded with a SIB byte, whose index is a register of its own, as amx's tile loads (Intel SDM 325462-093US Vol 2A 2.1.5, XED RM=4) |
| `REX2` |  | a rex2 prefix is part of its encoding, as jmpabs's (Intel APX 355828-009US 3.1.2.1, XED rex2_refining_prefix) |

### Length

```mach
pub def Length: u8
```

the vector length of a vex or evex opcode, as vex.l and evex.l'l number it, or LIG where it is ignored, as of a
scalar operation or a legacy row, written 0

### Opcode

```mach
pub rec Opcode {
    space:    Space;
    map:      u8;
    byte:     u8;
    simd:     Simd;
    size:     Size;
    address:  Address;
    flags:    Flags;
    reg:      u8;
    digit:    u8;
    rmdigit:  u8;
    scc:      u8;
    rm:       u8;
    opreg:    u8;
    memory:   u8;
    vvvv:     u8;
    mask:     u8;
    zeroing:  u8;
    rounding: u8;
    length:   Length;
    disp8:    u8;
    element:  u8;
    twin:     u8;
}
```

what every field of one row reads: the facts of its opcode, stated once

| Field | Type | |
| :--- | :--- | :--- |
| `space` | `Space` | its encoding space |
| `map` | `u8` | its opcode map: 0 for one byte, 1 for 0f, 2 for 0f 38, 3 for 0f 3a, NOW_MAP for 3dnow's 0f 0f, and vex's, evex's and xop's higher maps |
| `byte` | `u8` | its opcode byte, the low three bits clear where they hold a register, or 3dnow's suffix |
| `simd` | `Simd` | its mandatory prefix, vex.pp, evex.pp and xop.pp in their spaces |
| `size` | `Size` | the operand size it encodes |
| `address` | `Address` | the address size it encodes |
| `flags` | `Flags` | what else it states |
| `reg` | `u8` | the operand in ModRM.reg, field.NO_OPERAND when none is |
| `digit` | `u8` | the opcode extension in ModRM.reg, NO_DIGIT when an operand is there or there is no ModRM |
| `rmdigit` | `u8` | the opcode extension in ModRM.rm of a ModRM whose mod is 3, NO_DIGIT when an operand is there or none is fixed |
| `scc` | `u8` | the condition apx's ccmp and ctest hold in evex.aaa and v', NO_SCC for a row of none |
| `rm` | `u8` | the operand in ModRM.rm, a register or memory, field.NO_OPERAND when there is no ModRM |
| `opreg` | `u8` | the operand in the opcode byte's low three bits, field.NO_OPERAND when none is |
| `memory` | `u8` | the memory operand the segment and address-size prefixes apply to, the rm operand or an a0 to a3 move's address, field.NO_OPERAND when none |
| `vvvv` | `u8` | the operand in vex.vvvv, xop.vvvv or evex.vvvv and v', a source register, apx's new data destination, or the default flags of apx's ccmp and ctest as an enumerant in vvvv's low four bits, field.NO_OPERAND when none |
| `mask` | `u8` | the opmask operand in evex.aaa, an optional register of k1 to k7 whose absence is k0's no masking, field.NO_OPERAND when the row has none |
| `zeroing` | `u8` | the optional enumerant operand `{z}` evex.z holds, zeroing the elements the mask clears, field.NO_OPERAND when the row admits only merging |
| `rounding` | `u8` | the enumerant operand of embedded rounding or SAE, which evex.b and l'l hold on a register form, field.NO_OPERAND when none |
| `length` | `Length` | the vector length it encodes |
| `disp8` | `u8` | the power of two a compressed disp8 is scaled by (evex disp8*N, Intel SDM 325462-093US Vol 2A 2.7.5), its tuple type's N at the row's vector length and element size, 0 for a row of no scaling |
| `element` | `u8` | the power of two of the bytes of the element a broadcast repeats, N under broadcast, 0 where the memory operand admits none |
| `twin` | `u8` | the register numbers the encoding of the instruction this row gives way to reaches, as a vex row's 16 or a legacy row's 32 through rex2, 0 when this row is the instruction's preferred encoding. a row with a twin is taken when its operands name a register past that reach or a mask, zeroing, broadcast or rounding the twin has none of, or when the form names its encoding space |

## Functions

### legacy_size

```mach
pub fun legacy_size(w: u8, osz: bool, wide: bool, op: *Opcode) Size
```

the operand size the prefixes 66 (`osz`) and rex.w or rex2.w (`wide`) give legacy row `op` in code of width `w`: 66
is no fact of a row immune to it or whose mandatory prefix holds it, rex.w gives 64 bits in 64-bit code over 66, or
32 to a row that ignores it, as XED's IMMUNE_REXW(), and a row that defaults to 64 bits is 64 there without 66. a row
immune to 66 is 32 bits in 16-bit code, as XED's IMMUNE66()

### sized

```mach
pub fun sized(w: u8, osz: bool, wide: bool, op: *Opcode) bool
```

whether the prefixes 66 (`osz`) and w (`wide`) in code of width `w` give the operand size row `op` encodes. in the
legacy space 66 is the operand-size override unless the row's mandatory prefix holds it (MANDATORY), and rex.w no
fact of a row of no size but as W1 and WIG state. in the vex, evex and xop spaces 66 is pp's 01, the row's mandatory
prefix or its 16-bit operand size, and the width does not move the size: W gives 64 bits and no W 32

### admits

```mach
pub fun admits(w: u8, osz: bool, wide: bool, rex2: bool, op: *Opcode) bool
```

whether row `op` admits the prefixes 66 (`osz`), rex.w or rex2.w (`wide`) and a rex2 prefix (`rex2`) in code of width
`w`: they give its operand size, and a rex2 prefix is one it takes, with W clear where W set is another instruction,
and one it needs where it is part of its encoding

### address_of

```mach
pub fun address_of(w: u8, asz: bool) Address
```

the address size code of width `w` forms with an address-size override (`asz`) or without, as Address numbers it

### addressed

```mach
pub fun addressed(w: u8, asz: bool, op: *Opcode) bool
```

whether row `op` admits 67 (`asz`) in code of width `w`: any where it encodes no address size, else where the two
give its own

