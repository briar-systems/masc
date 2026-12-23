[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **fixup**

# masc.isa.x86.fixup

the x86 fixup kinds and their binding to mink's relocation kinds

a symbolic immediate, relative target, displacement or address takes one of
these kinds by the width of its field and what it is measured from. a
32-bit field that 64-bit code sign-extends, as a displacement under 64-bit
addressing or the immediate of an instruction of 64-bit operand size, is
ABS32S, which only x86_64's formats relocate (R_X86_64_32S), and the 64-bit
kinds are x86_64's alone as well: i386's formats have no 64-bit relocation.
a branch's 32-bit displacement is BRANCH32, which a format may route through
a stub, as R_X86_64_PLT32, where a rip-relative address stays PC32. elf
routes only a branch to a bare symbol so, and writes one to `foo+8` as PC32.
a displacement takes the kind of the address it is in, which the ModRM kind
chooses (masc.isa.x86.field), and a symbol may state another.

the kinds a symbol states by an elf specifier (masc.isa.x86.syntax) follow,
each bound on the architectures whose psABI has it, to its relocation there:
`@PLT` is R_X86_64_PLT32 on x86_64 and R_386_PLT32 on i386, `@TPOFF`
R_X86_64_TPOFF32 and R_386_TLS_LE_32, and the i386 kinds are i386's alone
(x86-64 psABI 1.0, 4.4 "Relocation Types", and i386 psABI 1.1, 2.6
"Relocation Types", with the tls models of Drepper's "ELF Handling For
Thread-Local Storage"). a displacement is written under the kind its address
takes the stated one as (PLACEMENTS): a pc-relative kind only in a
rip-relative address and an absolute one only outside one, the general
dynamic, initial-exec and tlsdesc kinds of i386 under their own kinds, which
x86_64 has none of. the encoder writes some as a kind that refines them by
the instruction they are in: `@GOTPCREL` as
R_X86_64_GOTPCRELX, REX_GOTPCRELX or CODE_4_GOTPCRELX in an instruction the
linker may relax, `@GOTTPOFF` and `@TLSDESC` as their CODE_4 and CODE_6
forms under rex2 and apx's evex, and i386's `@GOT` as R_386_GOT32X in a load
from a base register. `@TLSCALL` marks the indirect call of a tlsdesc
sequence, its relocation at the instruction's start.

mach-o's and coff's kinds are their own: mach-o's `@GOTPCREL` is
X86_64_RELOC_GOT, which the encoder writes as X86_64_RELOC_GOT_LOAD in a
64-bit mov load of no addend, and `@TLVP` X86_64_RELOC_TLV, both
rip-relative alone (Apple's mach-o/x86_64/reloc.h), and coff's `@SECREL32`
and `@IMGREL` IMAGE_REL_AMD64_SECREL and ADDR32NB and their i386 twins, both
absolute alone (Microsoft PE format, "COFF Relocations"). each format writes
only its own kinds, so an object of another refuses them. every kind is
offered to a consumer that builds code (masc.emit), the general and local
dynamic tls models included. a consumer states the kind a specifier spells,
and the encoder writes its refinement: the refined kinds, GOTPCRELX and its
CODE_4 and REX forms, the CODE_4 and CODE_6 forms of GOTTPOFF and TLSDESC,
GOT32X, TLS_IE_32, TLS_GD, TLS_GOTDESC and GOT_LOAD_PC32, are the encoder's
and a displacement refuses them stated.

Source: [`src/isa/x86/fixup.mach`](../../../../src/isa/x86/fixup.mach)

Uses types from [`masc.core.fixup`](../../core/fixup.md), [`masc.core.operand`](../../core/operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Placement`](#placement) | `rec` | the kind a displacement whose symbol states `fixup` is written as in a rip-relative address, in an absolute one and in the 64-bit absolute address of an a0 to a3 move, NO_FIXUP where the address takes no such relocation, as an absolute address takes no pc-relative kind |

| Functions | |
| :--- | :--- |
| [`placement`](#placement-1) | the placement of stated kind `fixup`, none for a kind no specifier states in a displacement |
| [`absolute`](#absolute) | the absolute kind of a field of `bits` bits, its 32-bit kind sign-extended when `extended` |
| [`relative`](#relative) | the pc-relative kind of a field of `bits` bits |
| [`refinement`](#refinement) | whether `fixup` is a kind the encoder writes in place of a stated one (`fixup.Binding.refines`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ABS8` | `masc.core.operand.FixupKind` | `1` |  |
| `ABS16` | `masc.core.operand.FixupKind` | `2` |  |
| `ABS32` | `masc.core.operand.FixupKind` | `3` |  |
| `ABS32S` | `masc.core.operand.FixupKind` | `4` |  |
| `ABS64` | `masc.core.operand.FixupKind` | `5` |  |
| `PC8` | `masc.core.operand.FixupKind` | `6` |  |
| `PC16` | `masc.core.operand.FixupKind` | `7` |  |
| `PC32` | `masc.core.operand.FixupKind` | `8` |  |
| `PC64` | `masc.core.operand.FixupKind` | `9` |  |
| `BRANCH32` | `masc.core.operand.FixupKind` | `10` |  |
| `PLT` | `masc.core.operand.FixupKind` | `11` |  |
| `GOTPCREL` | `masc.core.operand.FixupKind` | `12` |  |
| `GOTPCRELX` | `masc.core.operand.FixupKind` | `13` |  |
| `REX_GOTPCRELX` | `masc.core.operand.FixupKind` | `14` |  |
| `CODE_4_GOTPCRELX` | `masc.core.operand.FixupKind` | `15` |  |
| `GOT` | `masc.core.operand.FixupKind` | `16` |  |
| `GOT32X` | `masc.core.operand.FixupKind` | `17` |  |
| `GOT64` | `masc.core.operand.FixupKind` | `18` |  |
| `GOTOFF` | `masc.core.operand.FixupKind` | `19` |  |
| `GOTOFF64` | `masc.core.operand.FixupKind` | `20` |  |
| `PLTOFF64` | `masc.core.operand.FixupKind` | `21` |  |
| `TPOFF` | `masc.core.operand.FixupKind` | `22` |  |
| `TPOFF64` | `masc.core.operand.FixupKind` | `23` |  |
| `NTPOFF` | `masc.core.operand.FixupKind` | `24` |  |
| `DTPOFF` | `masc.core.operand.FixupKind` | `25` |  |
| `DTPOFF64` | `masc.core.operand.FixupKind` | `26` |  |
| `GOTTPOFF` | `masc.core.operand.FixupKind` | `27` |  |
| `CODE_4_GOTTPOFF` | `masc.core.operand.FixupKind` | `28` |  |
| `CODE_6_GOTTPOFF` | `masc.core.operand.FixupKind` | `29` |  |
| `TLS_IE_32` | `masc.core.operand.FixupKind` | `30` |  |
| `TLSGD` | `masc.core.operand.FixupKind` | `31` |  |
| `TLS_GD` | `masc.core.operand.FixupKind` | `32` |  |
| `TLSLD` | `masc.core.operand.FixupKind` | `33` |  |
| `TLSLDM` | `masc.core.operand.FixupKind` | `34` |  |
| `INDNTPOFF` | `masc.core.operand.FixupKind` | `35` |  |
| `GOTNTPOFF` | `masc.core.operand.FixupKind` | `36` |  |
| `TLSDESC` | `masc.core.operand.FixupKind` | `37` |  |
| `CODE_4_TLSDESC` | `masc.core.operand.FixupKind` | `38` |  |
| `TLS_GOTDESC` | `masc.core.operand.FixupKind` | `39` |  |
| `TLSCALL` | `masc.core.operand.FixupKind` | `40` |  |
| `GOT_PC32` | `masc.core.operand.FixupKind` | `41` |  |
| `GOT_LOAD_PC32` | `masc.core.operand.FixupKind` | `42` |  |
| `TLV_PC32` | `masc.core.operand.FixupKind` | `43` |  |
| `SECREL32` | `masc.core.operand.FixupKind` | `44` |  |
| `IMAGE32` | `masc.core.operand.FixupKind` | `45` |  |
| `COUNT` | `u32` | `51` | how many bindings BINDINGS holds |
| `BINDINGS` | `[COUNT]masc.core.fixup.Binding` | `[COUNT]fixup.Binding{...}` | each kind and the neutral relocation it becomes, in ascending order of kind, a kind whose relocation differs by architecture once for each |
| `PLACEMENT_COUNT` | `u32` | `19` | how many placements PLACEMENTS holds |
| `PLACEMENTS` | `[PLACEMENT_COUNT]Placement` | `[PLACEMENT_COUNT]Placement{...}` | the placements of the 32-bit kinds a specifier states |
| `DATA` | `[8]masc.core.fixup.Datum` | `[8]fixup.Datum{...}` | the kind of each datum basis and width the builder relocates |
| `DATA_COUNT` | `u32` | `8` |  |
| `PART_COUNT` | `u32` | `13` | how many parts there are |
| `PARTS` | `[PART_COUNT]masc.core.fixup.Part` | `[PART_COUNT]fixup.Part{...}` | the parts of an address x86's address kinds hold, each whole: an absolute address or immediate, a rip-relative displacement, a rip-relative displacement to the got slot of its symbol, elf's and mach-o's, and to the got slot of its thread pointer offset, which the loader alone writes as it does a got slot |

## Types

### Placement

```mach
pub rec Placement {
    fixup:    masc.core.operand.FixupKind;
    relative: masc.core.operand.FixupKind;
    absolute: masc.core.operand.FixupKind;
    wide:     masc.core.operand.FixupKind;
}
```

the kind a displacement whose symbol states `fixup` is written as in a rip-relative address, in an absolute one and
in the 64-bit absolute address of an a0 to a3 move, NO_FIXUP where the address takes no such relocation, as an
absolute address takes no pc-relative kind

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the stated kind |
| `relative` | `masc.core.operand.FixupKind` | its kind in a rip-relative address |
| `absolute` | `masc.core.operand.FixupKind` | its kind in a 32-bit absolute address |
| `wide` | `masc.core.operand.FixupKind` | its kind in a 64-bit absolute address |

## Functions

### placement

```mach
pub fun placement(fixup: masc.core.operand.FixupKind) opt[*Placement]
```

the placement of stated kind `fixup`, none for a kind no specifier states in a displacement

### absolute

```mach
pub fun absolute(bits: u8, extended: bool) masc.core.operand.FixupKind
```

the absolute kind of a field of `bits` bits, its 32-bit kind sign-extended when `extended`

### relative

```mach
pub fun relative(bits: u8) masc.core.operand.FixupKind
```

the pc-relative kind of a field of `bits` bits

### refinement

```mach
pub fun refinement(fixup: masc.core.operand.FixupKind) bool
```

whether `fixup` is a kind the encoder writes in place of a stated one (`fixup.Binding.refines`)

