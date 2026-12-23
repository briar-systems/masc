[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **fixup**

# masc.isa.aarch64.fixup

the aarch64 fixup kinds and their binding to mink's relocation kinds

a row's symbolic operand takes one of these kinds by default, as the aarch64
overlay's fixups topic states it per operand rule (gen/data/aarch64/fixups.txt),
and a specifier gives it another: `:lo12:` the low twelve bits an add or a
load or store of each access size takes, `:got:` the page of the symbol's got
entry and `:got_lo12:` its low bits, and the thread-local specifiers the kinds
of each tls model: tlsdesc's page, low bits and call, initial-exec's got entry
page and low bits, and local-exec's tprel and local-dynamic's dtprel parts of
an add, a load or store and a move wide, and under mach-o its own
spellings of the page, got and tlv kinds, `@PAGE` and the rest. each kind is bound to the relocation
kind it becomes: the neutral kinds every format's aarch64 set maps to its own
numbers, and elf's or mach-o's own for the forms only one relocates, as
mach-o's `@GOTPAGEOFF` and `@TLVPPAGEOFF` on an add, so the relocation
numbers stay mink's (ELF for the Arm 64-bit Architecture, aaelf64, "Static
AArch64 relocations" and "Thread-local storage relocations"). the data a
builder relocates take the absolute and pc-relative kinds of their width, and a thread-local variable's offset in its
module's block is DTPREL64 on a doubleword under elf and SECREL32 on a word under coff, which a specifier of the data's
own kind spells, and coff's code forms it from the variable's section offset, its high twelve bits on an add and its
low twelve on an add or a load or store of each size (PE Format, "ARM64 Processors": IMAGE_REL_ARM64_SECREL_HIGH12A,
SECREL_LOW12A and SECREL_LOW12L). the kinds of fields aaelf64 gives no relocation are local, written only as a
distance the builder knows.

Source: [`src/isa/aarch64/fixup.mach`](../../../../src/isa/aarch64/fixup.mach)

Uses types from [`masc.core.fixup`](../../core/fixup.md), [`masc.core.operand`](../../core/operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Group`](#group) | `rec` | the group of a move wide's value a fixup kind of its sixteen bits takes, which fixes the instruction's bits beyond them: its hw the group's place, and for a signed group a movz written as a movn, which the linker turns back into a movz where the value is not negative (aaelf64, "Group relocations") |

| Functions | |
| :--- | :--- |
| [`specified`](#specified) | whether a symbol takes fixup kind `kind` by a specifier alone, as an add's and a load's or store's twelve bits take theirs by `:lo12:`, so a bare symbol there is refused, and a register name is never read as one, as `add x0, x1, x2` |
| [`group_of`](#group_of) | the group fixup kind `kind` takes, none for a kind of no move wide |
| [`high`](#high) | whether fixup kind `kind` of an add's twelve bits takes the high twelve of a value, `:tprel_hi12:`, `:dtprel_hi12:` and coff's `:secrel_hi12:`, which shift the add's immediate by twelve |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `JUMP26` | `masc.core.operand.FixupKind` | `1` |  |
| `CALL26` | `masc.core.operand.FixupKind` | `2` |  |
| `CONDBR19` | `masc.core.operand.FixupKind` | `3` |  |
| `TSTBR14` | `masc.core.operand.FixupKind` | `4` |  |
| `LD_PREL_LO19` | `masc.core.operand.FixupKind` | `5` |  |
| `ADR_PREL_LO21` | `masc.core.operand.FixupKind` | `6` |  |
| `ADR_PREL_PG_HI21` | `masc.core.operand.FixupKind` | `7` |  |
| `ADD_ABS_LO12_NC` | `masc.core.operand.FixupKind` | `8` |  |
| `LDST8_LO12_NC` | `masc.core.operand.FixupKind` | `9` |  |
| `LDST16_LO12_NC` | `masc.core.operand.FixupKind` | `10` |  |
| `LDST32_LO12_NC` | `masc.core.operand.FixupKind` | `11` |  |
| `LDST64_LO12_NC` | `masc.core.operand.FixupKind` | `12` |  |
| `LDST128_LO12_NC` | `masc.core.operand.FixupKind` | `13` |  |
| `ADR_GOT_PAGE` | `masc.core.operand.FixupKind` | `14` |  |
| `LD64_GOT_LO12_NC` | `masc.core.operand.FixupKind` | `15` |  |
| `ABS16` | `masc.core.operand.FixupKind` | `16` |  |
| `ABS32` | `masc.core.operand.FixupKind` | `17` |  |
| `ABS64` | `masc.core.operand.FixupKind` | `18` |  |
| `PREL16` | `masc.core.operand.FixupKind` | `19` |  |
| `PREL32` | `masc.core.operand.FixupKind` | `20` |  |
| `PREL64` | `masc.core.operand.FixupKind` | `21` |  |
| `CMPBR9` | `masc.core.operand.FixupKind` | `22` |  |
| `PAUTH16` | `masc.core.operand.FixupKind` | `23` |  |
| `TLSDESC_ADR_PAGE21` | `masc.core.operand.FixupKind` | `24` |  |
| `TLSDESC_LD64_LO12` | `masc.core.operand.FixupKind` | `25` |  |
| `TLSDESC_ADD_LO12` | `masc.core.operand.FixupKind` | `26` |  |
| `TLSDESC_CALL` | `masc.core.operand.FixupKind` | `27` |  |
| `TLSIE_ADR_GOTTPREL_PAGE21` | `masc.core.operand.FixupKind` | `28` |  |
| `TLSIE_LD64_GOTTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `29` |  |
| `TLSLE_ADD_TPREL_HI12` | `masc.core.operand.FixupKind` | `30` |  |
| `TLSLE_ADD_TPREL_LO12` | `masc.core.operand.FixupKind` | `31` |  |
| `TLSLE_ADD_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `32` |  |
| `TLSLE_LDST8_TPREL_LO12` | `masc.core.operand.FixupKind` | `33` |  |
| `TLSLE_LDST8_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `34` |  |
| `TLSLE_LDST16_TPREL_LO12` | `masc.core.operand.FixupKind` | `35` |  |
| `TLSLE_LDST16_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `36` |  |
| `TLSLE_LDST32_TPREL_LO12` | `masc.core.operand.FixupKind` | `37` |  |
| `TLSLE_LDST32_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `38` |  |
| `TLSLE_LDST64_TPREL_LO12` | `masc.core.operand.FixupKind` | `39` |  |
| `TLSLE_LDST64_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `40` |  |
| `TLSLE_LDST128_TPREL_LO12` | `masc.core.operand.FixupKind` | `41` |  |
| `TLSLE_LDST128_TPREL_LO12_NC` | `masc.core.operand.FixupKind` | `42` |  |
| `TLSLE_MOVW_TPREL_G2` | `masc.core.operand.FixupKind` | `43` |  |
| `TLSLE_MOVW_TPREL_G1` | `masc.core.operand.FixupKind` | `44` |  |
| `TLSLE_MOVW_TPREL_G1_NC` | `masc.core.operand.FixupKind` | `45` |  |
| `TLSLE_MOVW_TPREL_G0` | `masc.core.operand.FixupKind` | `46` |  |
| `TLSLE_MOVW_TPREL_G0_NC` | `masc.core.operand.FixupKind` | `47` |  |
| `TLSLD_ADD_DTPREL_HI12` | `masc.core.operand.FixupKind` | `48` |  |
| `TLSLD_ADD_DTPREL_LO12` | `masc.core.operand.FixupKind` | `49` |  |
| `TLSLD_ADD_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `50` |  |
| `TLSLD_LDST8_DTPREL_LO12` | `masc.core.operand.FixupKind` | `51` |  |
| `TLSLD_LDST8_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `52` |  |
| `TLSLD_LDST16_DTPREL_LO12` | `masc.core.operand.FixupKind` | `53` |  |
| `TLSLD_LDST16_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `54` |  |
| `TLSLD_LDST32_DTPREL_LO12` | `masc.core.operand.FixupKind` | `55` |  |
| `TLSLD_LDST32_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `56` |  |
| `TLSLD_LDST64_DTPREL_LO12` | `masc.core.operand.FixupKind` | `57` |  |
| `TLSLD_LDST64_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `58` |  |
| `TLSLD_LDST128_DTPREL_LO12` | `masc.core.operand.FixupKind` | `59` |  |
| `TLSLD_LDST128_DTPREL_LO12_NC` | `masc.core.operand.FixupKind` | `60` |  |
| `TLSLD_MOVW_DTPREL_G2` | `masc.core.operand.FixupKind` | `61` |  |
| `TLSLD_MOVW_DTPREL_G1` | `masc.core.operand.FixupKind` | `62` |  |
| `TLSLD_MOVW_DTPREL_G1_NC` | `masc.core.operand.FixupKind` | `63` |  |
| `TLSLD_MOVW_DTPREL_G0` | `masc.core.operand.FixupKind` | `64` |  |
| `TLSLD_MOVW_DTPREL_G0_NC` | `masc.core.operand.FixupKind` | `65` |  |
| `MOVW_UABS_G0_NC` | `masc.core.operand.FixupKind` | `66` |  |
| `TLVP_LOAD_PAGE21` | `masc.core.operand.FixupKind` | `67` |  |
| `TLVP_LOAD_PAGEOFF12` | `masc.core.operand.FixupKind` | `68` |  |
| `GOT_LOAD_PAGEOFF12_ADD` | `masc.core.operand.FixupKind` | `69` |  |
| `TLVP_LOAD_PAGEOFF12_ADD` | `masc.core.operand.FixupKind` | `70` |  |
| `DTPREL64` | `masc.core.operand.FixupKind` | `71` |  |
| `SECREL32` | `masc.core.operand.FixupKind` | `72` |  |
| `SECREL_HI12` | `masc.core.operand.FixupKind` | `73` |  |
| `SECREL_LO12_ADD` | `masc.core.operand.FixupKind` | `74` |  |
| `SECREL_LO12_LDST8` | `masc.core.operand.FixupKind` | `75` |  |
| `SECREL_LO12_LDST16` | `masc.core.operand.FixupKind` | `76` |  |
| `SECREL_LO12_LDST32` | `masc.core.operand.FixupKind` | `77` |  |
| `SECREL_LO12_LDST64` | `masc.core.operand.FixupKind` | `78` |  |
| `SECREL_LO12_LDST128` | `masc.core.operand.FixupKind` | `79` |  |
| `COUNT` | `u32` | `77` | how many fixup kinds BINDINGS binds |
| `BINDINGS` | `[COUNT]masc.core.fixup.Binding` | `[COUNT]fixup.Binding{...}` | each fixup kind and the relocation kind it becomes, in ascending order of kind |
| `LOCAL_COUNT` | `u32` | `2` | how many local fixup kinds there are |
| `LOCALS` | `[LOCAL_COUNT]masc.core.operand.FixupKind` | `[LOCAL_COUNT]operand.FixupKind{...}` | the kinds aaelf64 gives no relocation, resolved to a label of the section and refused otherwise: cb\<cc>'s imm9 and autiasppc's imm16 |
| `GROUP_COUNT` | `u32` | `11` | how many groups there are |
| `GROUPS` | `[GROUP_COUNT]Group` | `[GROUP_COUNT]Group{...}` | the groups, in ascending order of fixup kind: tprel's and dtprel's g2, g1 and g0 checked signed and their g1_nc and g0_nc not, and the absolute g0_nc a move wide's symbol takes by default |
| `DATA_COUNT` | `u32` | `6` | how many data fixups there are |
| `DATA` | `[DATA_COUNT]masc.core.fixup.Datum` | `[DATA_COUNT]fixup.Datum{...}` | the data aaelf64 relocates: absolute and pc-relative halfwords, words and doublewords, R_AARCH64_ABS16 to ABS64 and R_AARCH64_PREL16 to PREL64 |
| `PART_COUNT` | `u32` | `13` | how many parts there are |
| `PARTS` | `[PART_COUNT]masc.core.fixup.Part` | `[PART_COUNT]fixup.Part{...}` | the parts of an address aaelf64's address kinds hold: a literal load's and adr's label whole, adrp's page of the address, of its got slot or of the got slot of its thread pointer offset, and the low twelve bits an add or a load or store adds to the page |

## Types

### Group

```mach
pub rec Group {
    fixup:  masc.core.operand.FixupKind;
    hw:     u8;
    signed: bool;
}
```

the group of a move wide's value a fixup kind of its sixteen bits takes, which fixes the instruction's bits beyond
them: its hw the group's place, and for a signed group a movz written as a movn, which
the linker turns back into a movz where the value is not negative (aaelf64, "Group relocations")

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the fixup kind |
| `hw` | `u8` | the halfword the group is, its value shifted left by 16 times it, as `:tprel_g1:` is 1 |
| `signed` | `bool` | whether the group is checked as a signed value, so the linker chooses between movz and movn |

## Functions

### specified

```mach
pub fun specified(kind: masc.core.operand.FixupKind) bool
```

whether a symbol takes fixup kind `kind` by a specifier alone, as an add's and a load's or store's twelve bits take
theirs by `:lo12:`, so a bare symbol there is refused, and a register name is never read
as one, as `add x0, x1, x2`

### group_of

```mach
pub fun group_of(kind: masc.core.operand.FixupKind) opt[*Group]
```

the group fixup kind `kind` takes, none for a kind of no move wide

### high

```mach
pub fun high(kind: masc.core.operand.FixupKind) bool
```

whether fixup kind `kind` of an add's twelve bits takes the high twelve of a value, `:tprel_hi12:`,
`:dtprel_hi12:` and coff's `:secrel_hi12:`, which shift the add's immediate by twelve

