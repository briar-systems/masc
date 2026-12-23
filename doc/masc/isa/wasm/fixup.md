[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **fixup**

# masc.isa.wasm.fixup

the wasm fixup kinds, the sites their relocations patch and their binding to mink's relocation kinds

every relocation type the linking convention defines is one kind here, in the order of the type codes, bound to the
kind of its row in `mink.format.wasm.reloc`, the neutral absolute or place-relative kind of its width for a memory
address word, so the relocation numbers stay mink's. a row's symbolic operand takes one of the instruction kinds by
default (`gen_row`), and a symbol states another, as a function's table index in an `i32.const` takes
TABLE_INDEX_SLEB, a position-independent address MEMORY_ADDR_REL_SLEB and a thread-local one MEMORY_ADDR_TLS_SLEB.

a kind's site is the field its relocation patches, as its row in mink states it: an unsigned or signed LEB128 padded
to the field's bytes, five for 32 bits and ten for 64, or a little-endian word of its width. a symbolic operand is written as its site's
zero, padded, so the link writes the value in place, and a resolved value with no relocation stays shortest. a field
states its encoding and width, and a kind is moved to its form at that width, so `i64.const` of a data address takes
MEMORY_ADDR_SLEB64 and a memarg's offset under a 64-bit memory MEMORY_ADDR_LEB64 whichever form the symbol named. a
kind with no form at a field's width, or of another encoding, relocates no such field and is refused there
(WebAssembly tool conventions, Linking, relocation sections).

Source: [`src/isa/wasm/fixup.mach`](../../../../src/isa/wasm/fixup.mach)

Uses types from [`masc.core.fixup`](../../core/fixup.md), [`masc.core.operand`](../../core/operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Encoding`](#encoding) | `def` | how a site's value is written |
| [`Site`](#site) | `rec` | the field a fixup kind's relocation patches, whose encoding, width and bytes are its row's in mink, the one owner of them: a run of LEB128 bytes or a word, signed where its range is, of its range's bits |

| Functions | |
| :--- | :--- |
| [`site_of`](#site_of) | the site of kind `kind`, none for no wasm kind |
| [`encoding_of`](#encoding_of) | how site `s` is written, from its row's field and range |
| [`bits_of`](#bits_of) | the width of site `s` in bits, its row's range's |
| [`bytes_of`](#bytes_of) | how many bytes site `s` takes, its row's field's |
| [`site_at`](#site_at) | the site of kind `kind` moved to its form at `bits`, of `encoding`, none where the kind relocates no such field |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FUNCTION_INDEX_LEB` | `masc.core.operand.FixupKind` | `1` |  |
| `TABLE_INDEX_SLEB` | `masc.core.operand.FixupKind` | `2` |  |
| `TABLE_INDEX_I32` | `masc.core.operand.FixupKind` | `3` |  |
| `MEMORY_ADDR_LEB` | `masc.core.operand.FixupKind` | `4` |  |
| `MEMORY_ADDR_SLEB` | `masc.core.operand.FixupKind` | `5` |  |
| `MEMORY_ADDR_I32` | `masc.core.operand.FixupKind` | `6` |  |
| `TYPE_INDEX_LEB` | `masc.core.operand.FixupKind` | `7` |  |
| `GLOBAL_INDEX_LEB` | `masc.core.operand.FixupKind` | `8` |  |
| `FUNCTION_OFFSET_I32` | `masc.core.operand.FixupKind` | `9` |  |
| `SECTION_OFFSET_I32` | `masc.core.operand.FixupKind` | `10` |  |
| `TAG_INDEX_LEB` | `masc.core.operand.FixupKind` | `11` |  |
| `MEMORY_ADDR_REL_SLEB` | `masc.core.operand.FixupKind` | `12` |  |
| `TABLE_INDEX_REL_SLEB` | `masc.core.operand.FixupKind` | `13` |  |
| `GLOBAL_INDEX_I32` | `masc.core.operand.FixupKind` | `14` |  |
| `MEMORY_ADDR_LEB64` | `masc.core.operand.FixupKind` | `15` |  |
| `MEMORY_ADDR_SLEB64` | `masc.core.operand.FixupKind` | `16` |  |
| `MEMORY_ADDR_I64` | `masc.core.operand.FixupKind` | `17` |  |
| `MEMORY_ADDR_REL_SLEB64` | `masc.core.operand.FixupKind` | `18` |  |
| `TABLE_INDEX_SLEB64` | `masc.core.operand.FixupKind` | `19` |  |
| `TABLE_INDEX_I64` | `masc.core.operand.FixupKind` | `20` |  |
| `TABLE_NUMBER_LEB` | `masc.core.operand.FixupKind` | `21` |  |
| `MEMORY_ADDR_TLS_SLEB` | `masc.core.operand.FixupKind` | `22` |  |
| `FUNCTION_OFFSET_I64` | `masc.core.operand.FixupKind` | `23` |  |
| `MEMORY_ADDR_LOCREL_I32` | `masc.core.operand.FixupKind` | `24` |  |
| `TABLE_INDEX_REL_SLEB64` | `masc.core.operand.FixupKind` | `25` |  |
| `MEMORY_ADDR_TLS_SLEB64` | `masc.core.operand.FixupKind` | `26` |  |
| `FUNCTION_INDEX_I32` | `masc.core.operand.FixupKind` | `27` |  |
| `MEMORY_ADDR_LOCREL_I64` | `masc.core.operand.FixupKind` | `28` |  |
| `COUNT` | `u32` | `28` | how many fixup kinds there are, which BINDINGS binds and SITES places |
| `BINDINGS` | `[COUNT]masc.core.fixup.Binding` | `[COUNT]fixup.Binding{...}` | each fixup kind and the neutral relocation kind it becomes, the same on wasm32 and wasm64, as the convention gives each width its own types |
| `ULEB` | `Encoding` | `0` |  |
| `SLEB` | `Encoding` | `1` |  |
| `WORD` | `Encoding` | `2` |  |
| `SITES` | `[COUNT]Site` | `[COUNT]Site{...}` | each kind's site, in the order of the kinds |
| `DATA_COUNT` | `u32` | `4` | how many data fixups there are |
| `DATA` | `[DATA_COUNT]masc.core.fixup.Datum` | `[DATA_COUNT]fixup.Datum{...}` | the data the convention relocates: memory addresses and their distances from the place, as words and doublewords |

## Types

### Encoding

```mach
pub def Encoding: u8
```

how a site's value is written

| Field | Type | |
| :--- | :--- | :--- |
| `ULEB` |  | an unsigned LEB128, padded to its field's bytes |
| `SLEB` |  | a signed LEB128, padded to its field's bytes |
| `WORD` |  | a little-endian word of its field's bytes |

### Site

```mach
pub rec Site {
    fixup: masc.core.operand.FixupKind;
    row:   *mink.reloc.row.Row;
    other: masc.core.operand.FixupKind;
}
```

the field a fixup kind's relocation patches, whose encoding, width and bytes are its row's in mink, the one owner of
them: a run of LEB128 bytes or a word, signed where its range is, of its range's bits

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the kind |
| `row` | `*mink.reloc.row.Row` | the row of `mink.format.wasm.reloc` its binding names, of the type code one less than the kind |
| `other` | `masc.core.operand.FixupKind` | the kind of the same relocation at the other width, as MEMORY_ADDR_LEB64 is MEMORY_ADDR_LEB's, operand.NO_FIXUP for a kind with one width, as an index's |

## Functions

### site_of

```mach
pub fun site_of(kind: masc.core.operand.FixupKind) opt[*Site]
```

the site of kind `kind`, none for no wasm kind

### encoding_of

```mach
pub fun encoding_of(s: *Site) Encoding
```

how site `s` is written, from its row's field and range

### bits_of

```mach
pub fun bits_of(s: *Site) u8
```

the width of site `s` in bits, its row's range's

### bytes_of

```mach
pub fun bytes_of(s: *Site) usize
```

how many bytes site `s` takes, its row's field's

### site_at

```mach
pub fun site_at(kind: masc.core.operand.FixupKind, encoding: Encoding, bits: u8) opt[*Site]
```

the site of kind `kind` moved to its form at `bits`, of `encoding`, none where the kind relocates no such field

