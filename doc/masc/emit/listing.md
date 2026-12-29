[masc](../README.md) / [emit](README.md) / **listing**

# masc.emit.listing

the builder's listing: source text printed from its statement record, which assembles alone to the same object

the listing is the record of what the caller asked the builder for, never
a reading of the bytes it encoded: each section's statements as they were
written, an instruction by its row as written and its values with symbols
as symbols, data, zero fill, alignments, data that name labels and
differences of labels, with the labels placed between them and the
symbols' bindings, visibilities, kinds, sizes and values declared before
the sections. masc's assembler reads it through the same builder, so what
the builder derives from a statement, as relaxation, folding and the
realign markers, it derives again.

every encoding choice the builder made is pinned in the text. an
instruction is spelled so that it reads back to the row the builder wrote
it in, with the same values, and so that the builder writes the statement
read back in that same form under the view the statement was written
under: its text is parsed again and given its forms by `build.forms`, the
one owner of that choice. a statement written under another view than the
object's is written under the dialect's directives that make it: its
narrowings of the object's selection, as risc-v's `.option push`, `.option
norvc` and `.option pop` keep an instruction full length that the object's
selection would compress, or else its restatement of the whole selection,
as `.option arch, rv64i2p1_zbb1p0`, and its state directives for the
axes the view sets otherwise, as x86's `.code32`. every section ends under
the object's view. the text is written in the syntax the listing is asked
for, after the dialect's directive that reads it, when it has one.

what the text cannot state is refused by a typed reason, naming the
section and offset or the label, with the output left as it was: a writer's
records, a frame rule no directive states, a view no directive of the
dialect states, a section the
assembler would read otherwise, a name it reads as another, and an
instruction no spelling reads back to that its bytes cannot state. a plain
instruction no spelling reads back to, as x86's `c1 c1 01` that `rol ecx, 1`
reads to the shorter d1 row, is written as the bytes the builder encoded
it to, its spelling after them as a comment, in an object of no mapping
symbols and a set with no typed stream, where data in code reads back to
the same bytes and defines nothing. a nameless section is written as the
directive that enters its kind by name, as `.text`, and reads back named as
that directive spells it, and one whose kind no directive enters is refused.
the first section of a name is entered by it, and every later one of that
name is opened apart by the dialect's unique number, as elf's
`.section .text, "ax", @progbits, unique, 1` and coff's
`.section .rdata, "dr", unique, 1`, so the text reads back to as many
sections as the builder holds. a section in no group that a link drops
unless something reaches it is stated on coff, whose plain sections a link
always keeps, by its leader, the first symbol placed in it, as
`.section .text, "xr", one_only, name`, whether or not another has its
name, and one no symbol leads, or that holds nothing, is plain, as its
object holds it. a section under a selection its own symbol leads is stated
on coff by the selection and no symbol, as `.section .pdata$f, "dr", discard`.
a dialect with no unique number, as mach-o's, refuses the
later section of a name. a copy
of a merged definition is written as the format holds it: on elf and coff
its own section in the group its copy signature signs, on mach-o an atom of
the coalesced section of its kind, its type word `coalesced`, its symbol a
weak definition, and the file cut at its symbols by
`.subsections_via_symbols`, which mach-o holds for the whole file and never
for one section. the copy's identity is stated by `.copy name, identity`
before the label that starts its atom, so the text reads back to the identity
mink's note carries. the symbols whose addresses the object states
significant are restated by `.addrsig`. the traits the source stated by the
format's attribute tag are restated by the dialect's attribute directive as
the source spelled them, and the sections the format holds traits in, as
elf's `.note.gnu.property`, by their bytes, so the text reads back to the
same traits. the traits the caller states, and its abi row, are the caller's
to give the assembler again, as they were the caller's to give the builder.
constant-time ranges are restated by `.ct_begin` and `.ct_end`, and data
regions by the directives of the dialect that begin and end them.

the line facts attached to the builder (`masc.emit.line`) are restated as
the `.file` lines of their table before the sections and a `.loc` before
each statement a location starts at, so the text assembled with the line
directives reads back to the same records. a location the text cannot
state, as one with an end column, is refused.

the builder's frames are restated from its frame facts, never from the
code, in the directives the format's unwind table is stated by, as mink's
lowering row names it: a dwarf table, or a compact one falling back to it,
by the call frame directives. `.cfi_startproc` follows the function's
label where the frame begins and `.cfi_endproc` stands where it ends, each
rule is its `.cfi_` directive before the statement it takes effect at, a
register by its name in the set's syntax, and the personality and
language data pointers are stated in the encoding the table writes them
in. the tables the source named are restated by `.cfi_sections`. a rule
that scales or marks a prologue or an epilogue, which no call frame
directive states, is refused, as is a frame on a format whose table no
directive the listing writes states.

a windows table is stated by the `.seh_` directives instead
(`masc.emit.seh`): `.seh_proc` follows the function's label and
`.seh_endproc` stands where the frame ends, each prologue step is the
unwind codes that state its rules, before the statement it takes effect
at, `.seh_endprologue` stands where the prologue ends, and the
personality routine is its `.seh_handler`. an epilogue is
`.seh_startepilogue` where it begins, the codes of each of its steps, and
`.seh_endepilogue` before its return. on arm64 every prologue or epilogue
instruction but the return whose step states no code is a `.seh_nop`. a
frame no unwind code states is refused.

Source: [`src/emit/listing.mach`](../../../src/emit/listing.mach)

Uses types from [`masc.build.state`](../build/state.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Options`](#options) | `rec` | what a listing is asked for |
| [`Refusal`](#refusal) | `rec` | why the builder's record was not listed |

| Functions | |
| :--- | :--- |
| [`write`](#write) | the listing of the finished builder `b` appended to `out`: source text that assembles alone, through masc's assembler under the object's selection and the traits the builder was given, to the same sections and relocations |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNFINISHED` | `str` | `"the builder has not handed its object over, so its record is not final"` | why a builder has no text that reads back to it |
| `RECORDS` | `str` | `"a writer states records on the object, which no statement states"` |  |
| `TWICE` | `str` | `"two sections of one name, which the dialect keeps no two of apart"` |  |
| `NAMELESS_SECTION` | `str` | `"nameless section whose kind no directive of the dialect enters"` |  |
| `DISPOSITION` | `str` | `"section disposition no .section states"` |  |
| `SECTION` | `str` | `"section whose kind and flags no .section reads back to"` |  |
| `UNSIGNED` | `str` | `"copy whose signature states no name and identity"` |  |
| `GROUPED` | `str` | `"section in a comdat group that keeps a copy by a rule no .section of the dialect states"` |  |
| `OWNED` | `str` | `"link-order or associative section whose owner is opened after it, or which the dialect's .section does not tie to another"` |  |
| `QUOTED` | `str` | `"name that cannot be written in a string"` |  |
| `UNSPELLED` | `str` | `"label name the text cannot spell, because it holds a control byte"` |  |
| `BINDING` | `str` | `"symbol binding no directive states"` |  |
| `SEARCH` | `str` | `"weak external search no directive states"` |  |
| `VISIBILITY` | `str` | `"symbol visibility no directive states"` |  |
| `TYPE` | `str` | `"symbol kind no .type states"` |  |
| `PRIVATE` | `str` | `"local symbol whose name the assembler keeps out of the symbol table"` |  |
| `NAMED_LOCAL` | `str` | `"label the object holds as no symbol, whose name the assembler makes one"` |  |
| `UNDEFINED` | `str` | `"local symbol that is never defined, which the assembler refuses"` |  |
| `DUPLICATE` | `str` | `"two labels spelled alike"` |  |
| `VIEW` | `str` | `"view that no directive of the dialect states"` |  |
| `UNNAMED_REGISTER` | `str` | `"frame register the set's syntax names no way"` |  |
| `MODES` | `str` | `"assembler mode value that no directive of the dialect states"` |  |
| `FRAMES` | `str` | `"frame on a format whose unwind table no call frame directive the listing writes states"` |  |
| `FRAME_RULE` | `str` | `"frame rule no call frame directive states, such as an offset that scales or a prologue or epilogue mark"` |  |
| `SAVE_WIDTH` | `str` | `"register saved at a width other than its natural one, which no call frame directive states"` |  |
| `UNEVEN` | `str` | `"arm64 prologue or epilogue whose instructions are not four bytes each, which its unwind codes count"` |  |
| `FRAME_FUNCTION` | `str` | `"frame whose function's label is not placed where it begins, which .cfi_startproc names it by"` |  |
| `FRAME_ORDER` | `str` | `"frames out of the order of their sections and starts, in which the text begins them"` |  |
| `ATTRIBUTE` | `str` | `"trait stated by an attribute tag, which the dialect has no directive to state"` |  |
| `RAW` | `str` | `"instruction stated by its encoding, which the dialect has no directive to state"` |  |
| `NO_BYTE` | `str` | `"the set's source dialect has no one-byte data directive"` |  |
| `NO_WORD` | `str` | `"the set's source dialect has no four-byte data directive for a bridge's type word"` |  |
| `BRIDGES` | `str` | `"bridges the dialect states no section for"` |  |
| `BRIDGE_ROLE` | `str` | `"bridge role no type word of the dialect states"` |  |
| `NO_WIDTH` | `str` | `"the set's source dialect has no data directive of this width"` |  |
| `UNREAD` | `str` | `"instruction whose spelling does not read back to the row and values the builder wrote"` |  |
| `KINDED` | `str` | `"datum of a stated relocation kind, which no data directive of the source dialect states"` |  |
| `UNNAMED_RELOCATION` | `str` | `"relocation stated by itself of a kind the object's format names no row of"` |  |
| `UNPINNED` | `str` | `"instruction the assembler would write in another form under its view"` |  |
| `UNMARKED` | `str` | `"instruction written in a form no marker of its set's forms spells"` |  |
| `DEFINED` | `str` | `"instruction that breaks what the stream before it defined"` |  |
| `MEMORY` | `str` | `"out of memory"` |  |

## Types

### Options

```mach
pub rec Options {
    dialect: *masc.format.dialect.Dialect;
}
```

what a listing is asked for

| Field | Type | |
| :--- | :--- | :--- |
| `dialect` | `*masc.format.dialect.Dialect` | the assembly dialect of the format the object is written in (`masc.format.dialect`), which states the names the assembler reading the listing keeps out of the symbol table, as elf's `.L`, and how a section is kept apart from another of its name |

### Refusal

```mach
pub rec Refusal {
    failure: mink.base.fail.Fail;
    label:   u32;
}
```

why the builder's record was not listed

| Field | Type | |
| :--- | :--- | :--- |
| `failure` | `mink.base.fail.Fail` | what was refused, one of the wordings above, in the section it was found in at its offset, or of the object as a whole or a label, citing the printer's wording when an instruction's values have no spelling |
| `label` | `u32` | the label it is about, operand.NO_SYMBOL for none: a handle of the builder's, which mink's failure names no field for |

## Functions

### write

```mach
pub fun write(b: *masc.build.state.Builder, options: Options, out: *std.collections.vector.Vector[u8]) err[Refusal]
```

the listing of the finished builder `b` appended to `out`: source text that assembles alone, through masc's assembler
under the object's selection and the traits the builder was given, to the same sections and relocations

| Parameter | |
| :--- | :--- |
| **returns** | ok, or the first fact the text cannot state, with `out` as it was |

