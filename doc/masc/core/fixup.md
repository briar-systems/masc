[masc](../README.md) / [core](README.md) / **fixup**

# masc.core.fixup

the fixups of an instruction set past its operands' own: how its fixup kinds bind to mink's relocation kinds, the
kinds no format relocates, the kinds its data and its label differences take, the kinds whose relocation covers a
sequence or carries a marker, and how an immediate's pc-relative kind folds into a number

a set-local fixup kind becomes a neutral relocation kind through its
binding, or is local, a distance the builder writes only when it knows it. a datum's kind is chosen by its basis and width, a difference of
two labels across code the linker may resize by its encoding and width, a span names
the instructions one relocation covers and the marker that rides beside
it under the assembler modes it states, and a fold states the number an
immediate holds for a distance the builder knows.

Source: [`src/core/fixup.mach`](../../../src/core/fixup.mach)

Uses types from [`masc.core.mode`](mode.md), [`masc.core.operand`](operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Binding`](#binding) | `rec` | a set-local fixup kind and the neutral relocation kind it becomes on some architectures |
| [`Added`](#added) | `rec` | the kind a bound kind is written as where the instruction states an addend to its symbol, on some formats, as an elf branch to `foo` is R_X86_64_PLT32 and one to `foo+8` or `foo-4` R_X86_64_PC32, since a plt stub has no offset, where mach-o's X86_64_RELOC_BRANCH takes either |
| [`Formats`](#formats) | `rec` | formats as a pointer to static rows of mink's catalog and a count |
| [`Arches`](#arches) | `rec` | architectures as a pointer to static rows of mink's catalog and a count |
| [`Bindings`](#bindings) | `rec` | bindings as a pointer to static bindings and a count, nil and 0 for a set with no fixups |
| [`Locals`](#locals) | `rec` | fixup kinds no format relocates, as aarch64's cb\<cc> imm9 and autiasppc imm16, which aaelf64 gives no relocation |
| [`Basis`](#basis) | `def` | what a datum's value is measured from |
| [`Datum`](#datum) | `rec` | the fixup kind a datum of one basis and width takes |
| [`Data`](#data) | `rec` | data fixups as a pointer to static rows and a count |
| [`Encoding`](#encoding) | `def` | how a value the layout settles is written into its field |
| [`Pair`](#pair) | `rec` | the fixup kinds a difference of two labels of one encoding and width takes when the linker may resize code between them, as risc-v's add32 and sub32 or set_uleb128 and sub_uleb128: the field holds the label added less the label subtracted once both are relocated |
| [`Pairs`](#pairs) | `rec` | pairs as a pointer to static rows and a count |
| [`Span`](#span) | `rec` | a fixup kind whose relocation covers instructions after the one it rides on, as risc-v's call pair, whose relocation patches its auipc and the jalr after it, or that carries a marker beside it, as risc-v's hi20 carries RELAX while the source is relaxed |
| [`Spans`](#spans) | `rec` | spans as a pointer to static spans and a count, in ascending order of fixup kind |
| [`Measure`](#measure) | `def` | what the distance a fold takes is measured to |
| [`Fold`](#fold) | `rec` | how an immediate operand whose symbol takes a pc-relative fixup kind folds into a number, as risc-v's auipc and addi of `lla` to a local label fold into the high and low parts of the distance |
| [`Folds`](#folds) | `rec` | folds as a pointer to static rows and a count, in ascending order of fixup kind |
| [`Piece`](#piece) | `def` | what part of the address a fixup kind's relocation computes a field holds, which the constant-time walk reads to place an address a symbol forms |
| [`Part`](#part) | `rec` | the part of its symbol's address a fixup kind's field holds |
| [`Parts`](#parts) | `rec` | parts as a pointer to static rows and a count, in ascending order of fixup kind |

| Functions | |
| :--- | :--- |
| [`added`](#added-1) | the kind binding `b` is written as where the instruction states an addend, in an object of format `format`, NO_FIXUP where it is written as itself |
| [`binds`](#binds) | whether binding `b` binds its kind on architecture `arch` |
| [`local`](#local) | whether `fixup` is one of `all`, a binary search |
| [`span_of`](#span_of) | the span of fixup kind `fixup`, a binary search of `all`, none when its relocation covers only its own instruction and carries no marker |
| [`fold_of`](#fold_of) | the fold of fixup kind `fixup`, a binary search of `all`, none when an immediate of that kind never folds |
| [`piece_of`](#piece_of) | the part fixup kind `fixup` holds, a binary search of `all`, NO_PIECE for a kind of no row |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EVERY_FORMAT` | `Formats` | `Formats{...}` | every format an object is written in |
| `EVERY_ARCH` | `Arches` | `Arches{...}` | every architecture the set serves |
| `NO_BINDINGS` | `Bindings` | `Bindings{...}` |  |
| `NO_LOCALS` | `Locals` | `Locals{...}` | the locals of a set whose every fixup kind is bound |
| `ABSOLUTE` | `Basis` | `0` |  |
| `RELATIVE` | `Basis` | `1` |  |
| `MAX_WIDTH` | `u8` | `8` | the widest datum, in bytes |
| `NO_DATA` | `Data` | `Data{...}` | the data fixups of a set with none |
| `FIXED` | `Encoding` | `0` |  |
| `ULEB` | `Encoding` | `1` |  |
| `SLEB` | `Encoding` | `2` |  |
| `NO_PAIRS` | `Pairs` | `Pairs{...}` | the pairs of a set whose linker never resizes code, so a difference within a section always folds |
| `NO_SPANS` | `Spans` | `Spans{...}` | the spans of a set whose every relocation covers only its own instruction and carries no marker |
| `SELF` | `Measure` | `0` |  |
| `PARTNER` | `Measure` | `1` |  |
| `NO_FOLDS` | `Folds` | `Folds{...}` | the folds of a set whose immediates never fold a symbol |
| `NO_PIECE` | `Piece` | `0` |  |
| `WHOLE` | `Piece` | `1` |  |
| `HIGH` | `Piece` | `2` |  |
| `LOW` | `Piece` | `3` |  |
| `NO_PARTS` | `Parts` | `Parts{...}` | the parts of a set that states none, whose addresses the walk never places by a symbol |

## Types

### Binding

```mach
pub rec Binding {
    fixup:   masc.core.operand.FixupKind;
    kind:    *mink.model.reloc.Kind;
    arches:  Arches;
    added:   Added;
    refines: masc.core.operand.FixupKind;
}
```

a set-local fixup kind and the neutral relocation kind it becomes on some architectures. a kind is bound once, or
once per architecture where its relocation differs by architecture, as x86's `@PLT` is R_X86_64_PLT32 on x86_64 and
R_386_PLT32 on i386, so no two of its bindings name one architecture

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set-local kind |
| `kind` | `*mink.model.reloc.Kind` | the row of mink's relocation kinds it maps to |
| `arches` | `Arches` | the architectures of the set it is bound on, EVERY_ARCH for every one, as x86's sign-extended 32-bit field is bound on x86_64 alone, the one architecture whose formats relocate it. on any other the kind is unbound, so an instruction that takes it there is refused |
| `added` | `Added` | the kind written in its place where the instruction states its symbol with an addend, NO_FIXUP in its fixup for none |
| `refines` | `masc.core.operand.FixupKind` | the kind a symbol states that the encoder writes as this one by the instruction and address it is in, as x86's GOTPCREL becomes R_X86_64_REX_GOTPCRELX in a load the linker may relax, so text spells this kind by the specifier of the kind it refines. NO_FIXUP for a kind stated as itself |

### Added

```mach
pub rec Added {
    fixup:   masc.core.operand.FixupKind;
    formats: Formats;
}
```

the kind a bound kind is written as where the instruction states an addend to its symbol, on some formats, as an
elf branch to `foo` is R_X86_64_PLT32 and one to `foo+8` or `foo-4` R_X86_64_PC32, since a plt stub has no offset,
where mach-o's X86_64_RELOC_BRANCH takes either. the addend is the one the instruction states, never one an equate
holds, so a branch to `bar` of `.set bar, foo+8` goes through the plt

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set's kind written in its place, NO_FIXUP for none |
| `formats` | `Formats` | the formats it is written on, EVERY_FORMAT for every one |

### Formats

```mach
pub rec Formats {
    at:  **mink.catalog.format.Format;
    len: u32;
}
```

formats as a pointer to static rows of mink's catalog and a count

### Arches

```mach
pub rec Arches {
    at:  **mink.catalog.arch.Arch;
    len: u32;
}
```

architectures as a pointer to static rows of mink's catalog and a count

### Bindings

```mach
pub rec Bindings {
    at:  *Binding;
    len: u32;
}
```

bindings as a pointer to static bindings and a count, nil and 0 for a set with no fixups

### Locals

```mach
pub rec Locals {
    at:  *masc.core.operand.FixupKind;
    len: u32;
}
```

fixup kinds no format relocates, as aarch64's cb\<cc> imm9 and autiasppc imm16, which aaelf64 gives no relocation. a
local kind is plainly pc-relative: the builder writes the distance to a label it measures, a label of the
instruction's own section that other objects cannot preempt with no instruction the linker may resize between, and
refuses any other target, since only a relocation could reach it. a kind is local or bound,
never both

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*masc.core.operand.FixupKind` | the kinds, in ascending order |
| `len` | `u32` | how many |

### Basis

```mach
pub def Basis: u8
```

what a datum's value is measured from

| Field | Type | |
| :--- | :--- | :--- |
| `ABSOLUTE` |  | the target's address |
| `RELATIVE` |  | the distance from the datum's own place, as `.4byte sym - .` |

### Datum

```mach
pub rec Datum {
    basis: Basis;
    width: u8;
    fixup: masc.core.operand.FixupKind;
}
```

the fixup kind a datum of one basis and width takes

| Field | Type | |
| :--- | :--- | :--- |
| `basis` | `Basis` | what its value is measured from |
| `width` | `u8` | its width in bytes, 1 to MAX_WIDTH |
| `fixup` | `masc.core.operand.FixupKind` | the set-local fixup kind, bound like an operand's |

### Data

```mach
pub rec Data {
    at:  *Datum;
    len: u32;
}
```

data fixups as a pointer to static rows and a count

### Encoding

```mach
pub def Encoding: u8
```

how a value the layout settles is written into its field

| Field | Type | |
| :--- | :--- | :--- |
| `FIXED` |  | in its field's width of bytes, in the set's byte order |
| `ULEB` |  | as an unsigned leb128, its length its value's, never shorter than an earlier pass of the layout made it |
| `SLEB` |  | as a signed leb128, alike |

### Pair

```mach
pub rec Pair {
    width:    u8;
    add:      masc.core.operand.FixupKind;
    sub:      masc.core.operand.FixupKind;
    encoding: Encoding;
}
```

the fixup kinds a difference of two labels of one encoding and width takes when the linker may resize code between
them, as risc-v's add32 and sub32 or set_uleb128 and sub_uleb128: the field holds the label added less the label
subtracted once both are relocated

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u8` | its width in bytes, 1 to MAX_WIDTH, for a FIXED encoding, and 0 for a leb128 |
| `add` | `masc.core.operand.FixupKind` | the set-local fixup kind that adds the label added and the addend |
| `sub` | `masc.core.operand.FixupKind` | the set-local fixup kind that subtracts the label subtracted |
| `encoding` | `Encoding` | how the field is written, FIXED when a row leaves it out |

### Pairs

```mach
pub rec Pairs {
    at:  *Pair;
    len: u32;
}
```

pairs as a pointer to static rows and a count

### Span

```mach
pub rec Span {
    fixup:  masc.core.operand.FixupKind;
    count:  u32;
    marker: masc.core.operand.FixupKind;
    when:   masc.core.mode.Settings;
}
```

a fixup kind whose relocation covers instructions after the one it rides on, as risc-v's call pair, whose
relocation patches its auipc and the jalr after it, or that carries a marker beside it, as risc-v's hi20 carries
RELAX while the source is relaxed. the builder writes the instructions it covers as one sequence, in the form the
relocation fixes, refuses it outside one, and attaches its marker whatever built it while the assembler modes the
instruction is written under hold `when`

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set-local kind |
| `count` | `u32` | how many instructions it covers, the one it rides on first, 1 for one that covers only its own and carries a marker |
| `marker` | `masc.core.operand.FixupKind` | the marker fixup kind that rides beside it, as risc-v's RELAX lets the linker relax a call, operand.NO_FIXUP for none |
| `when` | `masc.core.mode.Settings` | the settings of the set's assembler modes under which the marker rides beside it, as risc-v's relax=relax, mode.NO_SETTINGS for every one |

### Spans

```mach
pub rec Spans {
    at:  *Span;
    len: u32;
}
```

spans as a pointer to static spans and a count, in ascending order of fixup kind

### Measure

```mach
pub def Measure: u8
```

what the distance a fold takes is measured to

| Field | Type | |
| :--- | :--- | :--- |
| `SELF` |  | the fixup's own symbol, from the instruction's anchor, as risc-v's pcrel_hi20 to a local label |
| `PARTNER` |  | the target of the SELF fold of the instruction its symbol labels, from that instruction's anchor, as risc-v's pcrel_lo12 names the label of its auipc and takes the distance the auipc's pcrel_hi20 measures |

### Fold

```mach
pub rec Fold {
    fixup:   masc.core.operand.FixupKind;
    measure: Measure;
    anchor:  masc.core.operand.Anchor;
    value:   fun(i64) i64;
}
```

how an immediate operand whose symbol takes a pc-relative fixup kind folds into a number, as risc-v's auipc and addi
of `lla` to a local label fold into the high and low parts of the distance. a relative operand and a pc-relative
address, as x86's rip-relative disp32, fold by their shape and take no row. a fold applies only where the builder
knows the distance before the layout ends: the target a label of the same section that other objects cannot
preempt, its kind plainly pc-relative and no instruction the linker may resize between, the instruction's own
marker included. a kind whose value needs what only the link places, as aarch64's adrp page of a section and its
:lo12:, never folds and takes no row. a PARTNER folds exactly when the SELF it names does

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set-local kind |
| `measure` | `Measure` | what the distance is measured to |
| `anchor` | `masc.core.operand.Anchor` | where the distance is measured from, the instruction's start or end, as the row's relative operands state theirs. a PARTNER takes its SELF's |
| `value` | `fun(i64) i64` | the number the immediate holds for a distance |

### Folds

```mach
pub rec Folds {
    at:  *Fold;
    len: u32;
}
```

folds as a pointer to static rows and a count, in ascending order of fixup kind

### Piece

```mach
pub def Piece: u8
```

what part of the address a fixup kind's relocation computes a field holds, which the constant-time walk reads to
place an address a symbol forms

| Field | Type | |
| :--- | :--- | :--- |
| `NO_PIECE` |  | none the walk places, the zero value, as a branch target, a tls offset or a kind the set states no part of |
| `WHOLE` |  | the address whole, as x86's rip-relative disp32 or a literal load's label |
| `HIGH` |  | its high part, which a LOW of the same address completes, as risc-v's hi20 and pcrel_hi20 and aarch64's page |
| `LOW` |  | its low part, completing a HIGH, as risc-v's lo12 and pcrel_lo12 and aarch64's :lo12: |

### Part

```mach
pub rec Part {
    fixup: masc.core.operand.FixupKind;
    piece: Piece;
}
```

the part of its symbol's address a fixup kind's field holds. whether it reaches the symbol through its got slot, and
whether a low part names the instruction of its high part as its partner, are the bound relocation kind's
(`reloc.GOT`, `reloc.PARTNER`), never stated here

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set-local kind |
| `piece` | `Piece` | the part |

### Parts

```mach
pub rec Parts {
    at:  *Part;
    len: u32;
}
```

parts as a pointer to static rows and a count, in ascending order of fixup kind

## Functions

### added

```mach
pub fun added(b: *Binding, format: *mink.catalog.format.Format) masc.core.operand.FixupKind
```

the kind binding `b` is written as where the instruction states an addend, in an object of format `format`, NO_FIXUP
where it is written as itself

### binds

```mach
pub fun binds(b: *Binding, arch: *mink.catalog.arch.Arch) bool
```

whether binding `b` binds its kind on architecture `arch`

### local

```mach
pub fun local(all: Locals, fixup: masc.core.operand.FixupKind) bool
```

whether `fixup` is one of `all`, a binary search

### span_of

```mach
pub fun span_of(all: Spans, fixup: masc.core.operand.FixupKind) opt[*Span]
```

the span of fixup kind `fixup`, a binary search of `all`, none when its relocation covers only its own instruction and
carries no marker

### fold_of

```mach
pub fun fold_of(all: Folds, fixup: masc.core.operand.FixupKind) opt[*Fold]
```

the fold of fixup kind `fixup`, a binary search of `all`, none when an immediate of that kind never folds

### piece_of

```mach
pub fun piece_of(all: Parts, fixup: masc.core.operand.FixupKind) Piece
```

the part fixup kind `fixup` holds, a binary search of `all`, NO_PIECE for a kind of no row

