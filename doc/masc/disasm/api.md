[masc](../README.md) / [disasm](README.md) / **api**

# masc.disasm.api

Source: [`src/disasm/api.mach`](../../../src/disasm/api.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Spelling`](#spelling) | `def` | how an instruction is spelled |
| [`Options`](#options) | `rec` | what a disassembly is asked for |
| [`File`](#file) | `rec` | an object file loaded whole through the format registry and read into mink's neutral model, which may borrow from the loaded file |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ARCH` | `str` | `"the set does not serve the object's architecture"` | why a disassembly is refused, whatever the object states |
| `NO_PARCEL` | `str` | `"the set states no parcel of its code"` |  |
| `NO_BYTE` | `str` | `"bytes no statement reads back to, which the set's source dialect has no one-byte data directive for"` |  |
| `STREAMED` | `str` | `"the object's context is already in a typed stream"` |  |
| `DEFINED` | `str` | `"instruction that breaks what the stream before it defined"` |  |
| `MEMORY` | `str` | `"out of memory"` |  |
| `REREAD` | `str` | `"text that reads back to another module than the format builds from the object"` |  |
| `SEQUENCE` | `str` | `"a line sequence no .loc states, such as a second one in its section, one with no row at its start, or one that ends before its section"` | the facts no directive the assembler reads states, each refused for its reason (#181), the source dialect's directives being those `masc.asm.core` reads: - line tables the line directives do not state (`masc.asm.line`): a section's rows run from a sequence's first row to   its section's end, one sequence per section, each row's `.loc` before the instruction or datum it starts at, so   a sequence of another extent, a row at its section's end and a row with an end column are refused - call frame records the call frame directives do not state (`masc.asm.cfi`): a frame begins from the set's starting   rules, names its function by the label placed where it begins and holds only rules a directive states, so other   starting rules, a rule the set's alignment factors do not divide, a scaled or narrow save, a prologue or epilogue   mark, a pointer no label names and overlapping frames are refused - link-order owners written after the sections they order: a link-order section is stated by its `.section` order   flag `o` and a name of the section it orders after, the section's own where its name alone enters it and no symbol   of another section has it, else an anchor the disassembler states at the section's start, which the assembler reads   back to the section only once it is placed |
| `ROW` | `str` | `"line row past its section's last statement"` |  |
| `NOTES` | `str` | `"the object states note records apart from any section, which no section the text writes holds"` |  |
| `ENTRIES` | `str` | `"the object states index entries, which disassembly does not write"` |  |
| `LIBRARY` | `str` | `"the object describes a shared library, which has no source"` |  |
| `GROUPED` | `str` | `"a section in a group no .section states, such as one that keeps copies by a rule other than any, or a nameless section's"` |  |
| `OWNED` | `str` | `"link-order or associative section whose owner is written after it, which no name reads back to before it is placed"` |  |
| `EMPTY` | `str` | `"section group no section is in, which no .section states"` |  |
| `SECTION` | `str` | `"section whose kind and flags no .section reads back to"` |  |
| `UNSIGNED` | `str` | `"a section in a comdat group whose signature is empty, which no .section states"` |  |
| `UNLED` | `str` | `"a section a link drops unless something reaches it that no symbol names, which no .section of the dialect states"` |  |
| `WARNED` | `str` | `"a warning the object hands the link, which no .section of the dialect states"` |  |
| `KINDLESS` | `str` | `"nameless section whose kind no directive of the dialect enters"` |  |
| `TWICE` | `str` | `"two sections of one name, which the dialect keeps no two of apart"` |  |
| `NAMELESS` | `str` | `"symbol with no name that no label stands for"` |  |
| `TWINNED` | `str` | `"two symbols of one name, which the text cannot tell apart"` |  |
| `LINELESS` | `str` | `"relocation naming the line table of a format that writes none the text can name"` |  |
| `QUOTED` | `str` | `"name that cannot be written in a string"` |  |
| `UNSPELLED` | `str` | `"a symbol name the text cannot spell, because it holds a control byte"` |  |
| `INSIGNIFICANT` | `str` | `"significant address of a symbol no label names"` |  |
| `VERSIONED` | `str` | `"symbol version record, which the text states only as part of the name"` |  |
| `BINDING` | `str` | `"symbol binding no directive states"` |  |
| `SEARCH` | `str` | `"weak external search no directive states"` |  |
| `BRIDGES` | `str` | `"bridges the dialect states no section for"` |  |
| `BRIDGE_ROLE` | `str` | `"bridge role no type word of the dialect states"` |  |
| `BRIDGED` | `str` | `"a bridge naming a symbol the text cannot name, such as a section's, a nameless one or one holding a control byte"` |  |
| `NO_WORD` | `str` | `"the set's source dialect has no four-byte data directive for a bridge's type word"` |  |
| `VISIBILITY` | `str` | `"symbol visibility no directive states"` |  |
| `TYPE` | `str` | `"symbol kind no .type states"` |  |
| `ENTRY` | `str` | `"symbol that names an index entry"` |  |
| `MARKER` | `str` | `"marker relocation that nothing printed rides beside"` |  |
| `UNTAKEN` | `str` | `"relocation no instruction operand or datum of the set takes"` |  |
| `DIFFERENCE` | `str` | `"relocation that subtracts a symbol of its own"` |  |
| `UNPAIRED` | `str` | `"relocation of one half of a difference without the other"` |  |
| `HELD` | `str` | `"relocated field that holds bits of its own"` |  |
| `NO_WIDTH` | `str` | `"the set's source dialect has no data directive of this width"` |  |
| `ZEROS` | `str` | `"relocation in a section of zero fill"` |  |
| `PAST` | `str` | `"label or relocation past its section's end"` |  |
| `FOLDED` | `str` | `"relocation to a place of its own section that the assembler resolves, which the text cannot keep"` |  |
| `MAPPED` | `str` | `"relocation against a mapping symbol, which marks a place and is no label the text can name"` |  |
| `WIDENED` | `str` | `"instruction that widens the selection to one the set cannot make, which the assembler refuses after it"` |  |
| `MARK_SELECTION` | `str` | `"code mark naming a selection the set does not read, or one the object's register file and state do not hold"` |  |
| `UNROWED` | `str` | `"relocation the object's format names no row of, which no .reloc states"` |  |
| `RAISED` | `str` | `"label or relocation in a section the object's format holds its traits in, which the text states as traits"` |  |
| `FRAMES` | `str` | `"frame on a format whose unwind table no call frame directive states"` |  |
| `FRAME_START` | `str` | `"frame whose starting rules are not the set's, which every .cfi_startproc begins from"` |  |
| `FRAME_FUNCTION` | `str` | `"frame whose function no label placed where it begins names, which .cfi_startproc names it by"` |  |
| `FRAME_POINTER` | `str` | `"personality or language data pointer no label the text states names"` |  |
| `FRAME_ORDER` | `str` | `"frames that overlap, which the text begins one at a time"` |  |
| `FRAME_RULE` | `str` | `"frame rule no call frame directive states, such as an offset that scales or a prologue or epilogue mark"` |  |
| `FRAME_FACTOR` | `str` | `"frame rule at an offset the alignment factors the set states its frames in do not divide"` |  |
| `SAVE_WIDTH` | `str` | `"register saved at a width other than its natural one, which no call frame directive states"` |  |
| `UNNAMED` | `str` | `"frame register the set's syntax names no way"` |  |
| `ALIASES` | `Spelling` | `0` |  |
| `FORMS` | `Spelling` | `1` |  |

## Types

### Spelling

```mach
pub def Spelling: u8
```

how an instruction is spelled

| Field | Type | |
| :--- | :--- | :--- |
| `ALIASES` |  | by the preferred alias of its row that applies, else its row's own form |
| `FORMS` |  | by its row's own form, whatever alias applies |

### Options

```mach
pub rec Options {
    spelling: Spelling;
    dialect:  *masc.format.dialect.Dialect;
    formats:  *mink.format.registry.Registry;
}
```

what a disassembly is asked for

| Field | Type | |
| :--- | :--- | :--- |
| `spelling` | `Spelling` | how each instruction is spelled. a sequence its relocation covers, as risc-v's `call`, is spelled by its sequence either way, since its instructions do not reassemble alone |
| `dialect` | `*masc.format.dialect.Dialect` | the assembly dialect the text is read back in (`masc.format.dialect`), which states how a section is kept apart from another of its name |
| `formats` | `*mink.format.registry.Registry` | the registry of the object's format, which names the sections the text enters, by whose conventions they are read back, states the sections it holds the traits in and the relocation rows a `.reloc` names its kind by, and builds the module a dialect whose text states one writes |

### File

```mach
pub rec File {
    loaded: mink.format.registry.Loaded;
    object: mink.model.object.Object;
    format: *mink.catalog.format.Format;
}
```

an object file loaded whole through the format registry and read into mink's neutral model, which may borrow from
the loaded file

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*mink.catalog.format.Format` | the format its magic names, whose assembly dialect the text it disassembles to is read back in |

