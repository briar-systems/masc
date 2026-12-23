[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **fixup**

# masc.isa.riscv.fixup

the risc-v fixup kinds and their binding to mink's relocation kinds

a row's symbolic operand takes one of these kinds by default, and a
specifier gives it another. each kind is bound to the neutral relocation
kind it becomes, so the relocation numbers stay mink's. the kinds are those
an instruction's operand can carry, TPREL_ADD and TLSDESC_PCREL_CALL being
the markers an add and a jalr of a tls sequence carry as operands, RELAX, the marker that rides beside a
call pair's relocation and lets the linker relax it, ALIGN, the marker of
code alignment the linker realigns after relaxing, and the kinds of the data
a builder relocates, with the pairs that relocate a difference of labels, and the thread-local offset a datum states.

Source: [`src/isa/riscv/fixup.mach`](../../../../src/isa/riscv/fixup.mach)

Uses types from [`masc.core.fixup`](../../core/fixup.md), [`masc.core.operand`](../../core/operand.md).

| Functions | |
| :--- | :--- |
| [`specified`](#specified) | whether a row field of fixup kind `kind` takes a symbol by a specifier alone, as it holds part of the symbol's value: an i or s type instruction's low twelve bits by `%lo`, `%pcrel_lo`, `%tprel_lo` or a tlsdesc low specifier, and a u type's high twenty by `%hi`, `%pcrel_hi` or a tprel, got, tls or tlsdesc high specifier |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HI20` | `masc.core.operand.FixupKind` | `1` |  |
| `LO12_I` | `masc.core.operand.FixupKind` | `2` |  |
| `LO12_S` | `masc.core.operand.FixupKind` | `3` |  |
| `PCREL_HI20` | `masc.core.operand.FixupKind` | `4` |  |
| `PCREL_LO12_I` | `masc.core.operand.FixupKind` | `5` |  |
| `PCREL_LO12_S` | `masc.core.operand.FixupKind` | `6` |  |
| `GOT_PCREL_HI20` | `masc.core.operand.FixupKind` | `7` |  |
| `TPREL_HI20` | `masc.core.operand.FixupKind` | `8` |  |
| `TPREL_LO12_I` | `masc.core.operand.FixupKind` | `9` |  |
| `TPREL_LO12_S` | `masc.core.operand.FixupKind` | `10` |  |
| `TPREL_ADD` | `masc.core.operand.FixupKind` | `11` |  |
| `TLS_GOT_PCREL_HI20` | `masc.core.operand.FixupKind` | `12` |  |
| `TLS_GD_PCREL_HI20` | `masc.core.operand.FixupKind` | `13` |  |
| `TLSDESC_HI20` | `masc.core.operand.FixupKind` | `14` |  |
| `TLSDESC_PCREL_LOAD_LO12` | `masc.core.operand.FixupKind` | `15` |  |
| `TLSDESC_PCREL_ADD_LO12` | `masc.core.operand.FixupKind` | `16` |  |
| `TLSDESC_PCREL_CALL` | `masc.core.operand.FixupKind` | `17` |  |
| `BRANCH12` | `masc.core.operand.FixupKind` | `18` |  |
| `JAL20` | `masc.core.operand.FixupKind` | `19` |  |
| `CALL_PAIR` | `masc.core.operand.FixupKind` | `20` |  |
| `CALL_PLT_PAIR` | `masc.core.operand.FixupKind` | `21` |  |
| `RVC_BRANCH` | `masc.core.operand.FixupKind` | `22` |  |
| `RVC_JUMP` | `masc.core.operand.FixupKind` | `23` |  |
| `RELAX` | `masc.core.operand.FixupKind` | `24` |  |
| `ALIGN` | `masc.core.operand.FixupKind` | `25` |  |
| `DATA32` | `masc.core.operand.FixupKind` | `26` |  |
| `DATA64` | `masc.core.operand.FixupKind` | `27` |  |
| `DATA32_PCREL` | `masc.core.operand.FixupKind` | `28` |  |
| `ADD8` | `masc.core.operand.FixupKind` | `29` |  |
| `ADD16` | `masc.core.operand.FixupKind` | `30` |  |
| `ADD32` | `masc.core.operand.FixupKind` | `31` |  |
| `ADD64` | `masc.core.operand.FixupKind` | `32` |  |
| `SUB8` | `masc.core.operand.FixupKind` | `33` |  |
| `SUB16` | `masc.core.operand.FixupKind` | `34` |  |
| `SUB32` | `masc.core.operand.FixupKind` | `35` |  |
| `SUB64` | `masc.core.operand.FixupKind` | `36` |  |
| `SET_ULEB128` | `masc.core.operand.FixupKind` | `37` |  |
| `SUB_ULEB128` | `masc.core.operand.FixupKind` | `38` |  |
| `DTPREL32` | `masc.core.operand.FixupKind` | `39` |  |
| `DTPREL64` | `masc.core.operand.FixupKind` | `40` |  |
| `COUNT` | `u32` | `40` | how many fixup kinds there are, which BINDINGS binds |
| `BINDINGS` | `[COUNT]masc.core.fixup.Binding` | `[COUNT]fixup.Binding{...}` | each fixup kind and the neutral relocation kind it becomes |
| `SPAN_COUNT` | `u32` | `15` | how many fixup kinds cover a sequence or carry a marker |
| `SPANS` | `[SPAN_COUNT]masc.core.fixup.Span` | `[SPAN_COUNT]fixup.Span{...}` | the relax policy: while the source is relaxed, R_RISCV_RELAX rides beside exactly these kinds, the ones the linker relaxes (psabi, "Linker Relaxation"), and nothing else, as no tls got or gd hi20, tlsdesc load, add or call, branch or compressed kind |
| `FOLD_COUNT` | `u32` | `3` | how many folds there are |
| `FOLDS` | `[FOLD_COUNT]masc.core.fixup.Fold` | `[FOLD_COUNT]fixup.Fold{...}` | the pc-relative pair to a label the assembler can measure, as `lla` to a local label, folds into its numbers when the source is not relaxed: the auipc's %pcrel_hi the high part of the distance from it, and the low part the instruction its %pcrel_lo names takes of that same distance |
| `DATA_COUNT` | `u32` | `3` | how many data fixups there are |
| `DATA` | `[DATA_COUNT]masc.core.fixup.Datum` | `[DATA_COUNT]fixup.Datum{...}` | the data the psabi relocates: absolute words and doublewords, and pc-relative words |
| `PAIR_COUNT` | `u32` | `5` | how many difference pairs there are |
| `PAIRS` | `[PAIR_COUNT]masc.core.fixup.Pair` | `[PAIR_COUNT]fixup.Pair{...}` | the psabi's pairs for a difference of labels across code the linker relaxes, R_RISCV_ADD8 to R_RISCV_SUB64, and R_RISCV_SET_ULEB128 with R_RISCV_SUB_ULEB128 for an unsigned leb128 |
| `PART_COUNT` | `u32` | `8` | how many parts there are |
| `PARTS` | `[PART_COUNT]masc.core.fixup.Part` | `[PART_COUNT]fixup.Part{...}` | the parts of an address the psabi's address kinds hold: lui's and auipc's high twenty bits, the got slot's through got_pcrel_hi20 and of its thread pointer offset's through tls_got_pcrel_hi20, and the low twelve an i or s type instruction adds, a pcrel_lo12 naming the auipc of its high part |

## Functions

### specified

```mach
pub fun specified(kind: masc.core.operand.FixupKind) bool
```

whether a row field of fixup kind `kind` takes a symbol by a specifier alone, as it holds part of the symbol's value:
an i or s type instruction's low twelve bits by `%lo`, `%pcrel_lo`, `%tprel_lo` or a tlsdesc low specifier, and a u
type's high twenty by `%hi`, `%pcrel_hi` or a tprel, got, tls or tlsdesc high specifier. a bare symbol there is
refused, and a register name is never read as one, as `addi a0, a1, a2`

