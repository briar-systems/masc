[masc](../README.md) / [asm](README.md) / **core**

# masc.asm.core

the core directives, as rows of the source model's directive table

sections and the section stack, symbol bindings, visibilities, types and
sizes, data, strings, leb128 and floating point values, alignment, fills,
equates and common storage, each a row over the model's operand syntaxes.
what differs per target is the set's: the integer data directives and
their widths, how `.align` reads, and the type prefixes. a section with no
stated attributes takes the object format's convention for its name, as
mink's naming states it. a section opened with the dialect's unique number, as elf's
`unique, 1`, is a section apart from the others of its name, entered again
only by that name and number. a section of a comdat group, its flags holding
`G` and its type followed by the group's signature and `comdat`, is a
section apart from the others of its name too, entered again by its name and
signature. a link-order section, its flags holding `o` and its type
followed by the symbol or section it is linked to, is ordered after that
section and kept apart from the others of its name by it. a group that is no
comdat group is refused, as mink's object holds comdat groups only, and so is
an exclusion, since the builder states none.

the grammar of `.section` and the directives that enter a section by its
own name are the dialect's (`masc.format.dialect.Sections`): elf's above,
mach-o's `segment,section, type, attributes`, whose type word mink's mach-o
naming classifies, and coff's `"flags", selection, symbol, unique, number`, whose flag
letters and selection words are the dialect's rows and whose content word
mink's coff naming classifies. each writes back as it reads, through
`macho_header` and `coff_header`, so the listing and the disassembler spell
a header the assembler reads to the same section.

Source: [`src/asm/core.mach`](../../../src/asm/core.mach)

Uses types from [`masc.asm.model`](model.md), [`masc.build.refusal`](../build/refusal.md), [`masc.build.state`](../build/state.md), [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unwritten`](#unwritten) | `tag` | why a section's header was not written |
| [`Lettered`](#lettered) | `rec` | what a coff flag string states: the content word of its last content letter, nil for none, and the neutral flags of a section that starts allocated |
| [`Keyed`](#keyed) | `rec` | a directive that enters an item of merged entries of a kind by its key, on every format, and the kind it enters: a nameless section of its own, or, where the format's files are cut at their symbols, the one nameless section of the key, as mirl places each literal |

| Functions | |
| :--- | :--- |
| [`conventional`](#conventional) | the attributes of a section named `name` with none stated, by the object format's naming `n` and the dialect's sections `d`: its convention's kind, that kind's flags and the key's element size, or bytes with no flags, collected as the format collects a section in no group, the name left for the caller to state |
| [`flag_string`](#flag_string) | the flag string that states `flags`, written to `out`, which holds FLAG_LETTERS bytes, none when a flag has no letter |
| [`section_type`](#section_type) | the type a `.section` states for the section `name` of `kind` with `flags` and entries of `entsize` so it reads back to that kind under the object format's naming `n`, none when no type does |
| [`coff_letters`](#coff_letters) | the flag string `spelled` read by the letters of the dialect's sections `d` |
| [`macho_header`](#macho_header) | the `.section` line that reads back, under mach-o's naming `n` and the dialect's sections `d`, to a section named `name` of `kind`, `flags` and entries of `entsize`, a literal pointer `pointer` bytes wide, appended to `out`: the name alone when its convention opens it so, else the name and the first type word that classifies it so, alone or with the first attribute that does, and every attribute that states what it carries of `flags` and `attributes` |
| [`coff_header`](#coff_header) | the `.section` line that reads back, under coff's naming `n` and the dialect's sections `d`, to a section named `name` of `kind`, `flags` and entries of `entsize`, under the selection of `rule`, nil for none, appended to `out` |
| [`named_section`](#named_section) | the section the dialect's directive at the row's parameter enters by its own name, as `.text`, opened as that name's convention states |
| [`keyed`](#keyed-1) | the keyed directive that enters a section of `kind`, none for a kind none enters |
| [`binding_directive`](#binding_directive) | the directive that gives a symbol binding `b`, the first row that does, none when none does |
| [`search_directive`](#search_directive) | the directive that makes a symbol a weak external searched for as `s`, the first row that does, none when none does |
| [`visibility_directive`](#visibility_directive) | the directive that gives a symbol visibility `v`, the first row that does, none when none does |
| [`type_spelling`](#type_spelling) | the `.type` spelling of symbol kind `kind`, the first that names it, none when none does |
| [`integers`](#integers) | each value of an integer data directive at the row's width, which the set states |
| [`symbols`](#symbols) | the layer of the rows dialect `d` states a symbol's kind and size by, nil for one that states neither |
| [`coff_class`](#coff_class) | the coff storage class of a symbol of binding `b` |
| [`begin`](#begin) | the assembly started in the section the dialect starts in, as `.text` on elf and `__TEXT,__text` on mach-o, opened as its convention states when something is first written to it, a label is placed in it or a directive names it, so a source whose first statement is a `.section` holds no empty starting section |
| [`kind_directive`](#kind_directive) | the directive of the dialect's sections `d` that enters a nameless section of `kind`, `flags` and entries of `entsize` by its key alone under the object format's naming `n`: the first that enters a section by a name whose convention opens it so, none when none does |
| [`format_name`](#format_name) | the name the object format gives a nameless section of `kind` and entries of `entsize` when it writes the object, none for a key the format has no name for |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNKNOWN_TYPE` | `str` | `"no section type has this name"` | the refusals of the section, comdat and symbol definition directives |
| `UNKNOWN_FLAG` | `str` | `"the section flag is not supported"` |  |
| `FLAGS_KIND` | `str` | `"the section's type cannot carry these flags"` |  |
| `NO_KIND` | `str` | `"the object format gives no kind to a section of this name, type and flags"` |  |
| `UNCOPIED` | `str` | `"a copy is entered from a section of its kind, and no section is current"` |  |
| `UNKEYED` | `str` | `"the object format names no section of merged entries of this element size"` |  |
| `NO_ENTSIZE` | `str` | `"the section of entries to merge states no entry size"` |  |
| `NEGATIVE` | `str` | `"the count is negative"` |  |
| `OVERSIZED` | `str` | `"the fill holds more bytes than a section can"` |  |
| `SECTION_NAME` | `str` | `"a section name is expected here"` |  |
| `SIGNATURE` | `str` | `"the signature of the section's group is expected here"` |  |
| `UNTYPED_GROUP` | `str` | `"the section group is stated with no section type"` |  |
| `PLAIN_GROUP` | `str` | `"the section group is no comdat group, and mink's object holds only comdat groups"` |  |
| `UNTYPED_ORDER` | `str` | `"the link-order section is stated with no section type"` |  |
| `LINKED` | `str` | `"the symbol or section a link-order section is linked to is expected here"` |  |
| `UNLINKED` | `str` | `"the linked-to symbol is in no section, nor names one, so far"` |  |
| `NO_FLOAT_FORMAT` | `str` | `"no ieee 754 format has the row's width"` |  |
| `SEGMENTED` | `str` | `` "a section named `segment,section` is expected here" `` |  |
| `UNKNOWN_ATTRIBUTE` | `str` | `"the neutral section holds nothing of this section attribute apart from its kind"` |  |
| `STUBS` | `str` | `"no section mink's object holds states a symbol stub size"` |  |
| `UNKNOWN_SELECTION` | `str` | `"no rule of mink's groups keeps this comdat selection"` |  |
| `COMDAT_SYMBOL` | `str` | `` "the comdat symbol is expected here, as a section's own symbol leads only an unwind section's selection or `one_only`" `` |  |
| `UNLED` | `str` | `"the associative leader is a symbol in no section, nor names one, so far"` |  |
| `DEFINING` | `str` | `"a symbol definition is opened while another is open"` |  |
| `UNDEFINING` | `str` | `` "the symbol definition directive has no `.def` open" `` |  |
| `UNENDED` | `str` | `` "the symbol definition is not closed by `.endef`" `` |  |
| `UNKNOWN_CLASS` | `str` | `"masc reads no such storage class, only 2 for external and 3 for static"` |  |
| `UNKNOWN_COFF_TYPE` | `str` | `"masc reads no such symbol type, only 32 for a function and 0 for none"` |  |
| `STATIC_EXTERNAL` | `str` | `"the symbol is bound locally and given the external storage class"` |  |
| `PROGBITS` | `str` | `"progbits"` | the type word of a section of bytes |
| `FLAG_LETTERS` | `usize` | `7` | how many letters a flag string has |
| `GROUP_LETTER` | `u8` | `'G'` | the letter of a `.section` flag string that puts the section in a group, which is no flag of the section |
| `ORDER_LETTER` | `u8` | `'o'` | the letter of a `.section` flag string that orders the section after the one it links to, as elf's link order, which is no flag of the section: the object's format derives it from the section's owner |
| `COMDAT` | `str` | `"comdat"` | the linkage word of a comdat group |
| `KEYED_COUNT` | `usize` | `2` | the keyed directives |
| `KEYED` | `[KEYED_COUNT]Keyed` | `[KEYED_COUNT]Keyed{...}` |  |
| `OBJECT` | `str` | `".object"` | the directive that names the object, which a source states over the name its maker gave |
| `CT_BEGIN` | `str` | `".ct_begin"` | the directives that begin and end a range of code built to run in constant time |
| `CT_END` | `str` | `".ct_end"` |  |
| `REGION_KIND` | `str` | `"data regions are of no word, jt8, jt16 or jt32"` |  |
| `ADDRSIG` | `str` | `".addrsig"` | the directive that states the significant addresses |
| `BUILD_VERSION` | `str` | `".build_version"` | the directives that state the system and versions an object is built for, and the word before the SDK's |
| `VERSION_MIN` | `str` | `".macosx_version_min"` |  |
| `SDK_WORD` | `str` | `"sdk_version"` |  |
| `UNKNOWN_PLATFORM` | `str` | `"no system masc builds for has this platform name"` |  |
| `VERSION_PARTS` | `str` | `"a version is its major number, a comma and its minor, and a comma and its update where it has one"` |  |
| `VERSION_RANGE` | `str` | `"the major number of a version is 1 to 65535 and the others are 0 to 255"` |  |
| `SDK_EXPECTED` | `str` | `"only sdk_version and a version may follow"` |  |
| `ALT_ENTRY` | `str` | `".alt_entry"` | the directives that state a further entry into an atom and a symbol a link keeps unreferenced |
| `NO_DEAD_STRIP` | `str` | `".no_dead_strip"` |  |
| `SYMBOL_INDEX` | `str` | `".symidx"` | the directive that names the symbol, and then the thunk, of the bridge being stated in the section the dialect states bridges in, a symbol table index only the object writer knows, as llvm-mc spells it (MCStreamer::emitCOFFSymbolIndex) |
| `UNKNOWN_RELOCATION` | `str` | `"the object's format names no kind of this relocation for the architecture"` | the refusals of a relocation stated by itself |
| `RELOCATION_PLACE` | `str` | `"the relocation place is neither an offset nor a label plus one"` |  |
| `RELOCATION_TARGET` | `str` | `"the relocation target is neither a label plus an addend nor a constant addend"` |  |
| `LAYER` | `masc.asm.model.Layer` | `model.Layer{...}` | the layer of the core rows |
| `TYPED_LAYER` | `masc.asm.model.Layer` | `model.Layer{...}` | the rows of a dialect that states a symbol's kind and size by `.type` and `.size` |
| `DEFINED_LAYER` | `masc.asm.model.Layer` | `model.Layer{...}` | the rows of a dialect that states them in a `.def` definition, checked closed when the assembly finishes |
| `COFF_FUNCTION` | `u64` | `0x20` | coff's symbol type of a function, its complex type function above no base type (pe format, "Type Representation") |
| `COFF_NOTYPE` | `u64` | `0` | coff's symbol type of a symbol of no type |
| `COFF_EXTERNAL` | `u64` | `2` | coff's storage class of a symbol another object may name (pe format, "Storage Class") |
| `COFF_STATIC` | `u64` | `3` | coff's storage class of a symbol only its own object names |

## Types

### Unwritten

```mach
pub tag Unwritten: u8 {
    kind;
    quoted;
    grouped;
    memory;
}
```

why a section's header was not written

| Case | Payload | |
| :--- | :--- | :--- |
| `kind` |  | no header of the dialect reads back to the section's kind, flags and element size |
| `quoted` |  | its name has no spelling the header takes, as a mach-o name that is not two plain parts |
| `grouped` |  | its group keeps a copy by a rule no word of the dialect states, or the dialect states no group |
| `memory` |  | the output did not grow |

### Lettered

```mach
pub rec Lettered {
    type:    str;
    flags:   mink.model.section.Flags;
    cleared: mink.model.section.Flags;
    bad:     opt[usize];
}
```

what a coff flag string states: the content word of its last content letter, nil for none, and the neutral flags of
a section that starts allocated

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `str` | the content word |
| `flags` | `mink.model.section.Flags` | the flags |
| `cleared` | `mink.model.section.Flags` | the flags a letter states the section lacks, as `r` states it is not writable |
| `bad` | `opt[usize]` | the index of a letter no row of the dialect reads, none when every one is |

### Keyed

```mach
pub rec Keyed {
    directive: str;
    kind:      *mink.model.section.Kind;
}
```

a directive that enters an item of merged entries of a kind by its key, on every format, and the kind it enters: a
nameless section of its own, or, where the format's files are cut at their symbols, the one nameless section of the
key, as mirl places each literal. the format's writer names the section and lowers it as it does any nameless
section of that key, as coff cuts merged strings into select-any sections of their own

| Field | Type | |
| :--- | :--- | :--- |
| `directive` | `str` | its name, whose one operand is the entries' element size |
| `kind` | `*mink.model.section.Kind` | the merged kind |

## Functions

### conventional

```mach
pub fun conventional(n: *mink.format.contract.Naming, d: *masc.format.dialect.Sections, name: View) masc.build.state.Spec
```

the attributes of a section named `name` with none stated, by the object format's naming `n` and the dialect's
sections `d`: its convention's kind, that kind's flags and the key's element size, or bytes with no flags, collected
as the format collects a section in no group, the name left for the caller to state

### flag_string

```mach
pub fun flag_string(flags: mink.model.section.Flags, out: *u8) opt[usize]
```

the flag string that states `flags`, written to `out`, which holds FLAG_LETTERS bytes, none when a flag has no letter

### section_type

```mach
pub fun section_type(n: *mink.format.contract.Naming, name: View, kind: *mink.model.section.Kind, flags: mink.model.section.Flags, entsize: u64) opt[str]
```

the type a `.section` states for the section `name` of `kind` with `flags` and entries of `entsize` so it reads back
to that kind under the object format's naming `n`, none when no type does

### coff_letters

```mach
pub fun coff_letters(d: *masc.format.dialect.Sections, spelled: View) Lettered
```

the flag string `spelled` read by the letters of the dialect's sections `d`

### macho_header

```mach
pub fun macho_header(out: *std.collections.vector.Vector[u8], n: *mink.format.contract.Naming, d: *masc.format.dialect.Sections, name: View, kind: *mink.model.section.Kind, flags: mink.model.section.Flags, entsize: u64, attributes: u64, pointer: u64, grouped: bool, coalesced: bool) err[Unwritten]
```

the `.section` line that reads back, under mach-o's naming `n` and the dialect's sections `d`, to a section named
`name` of `kind`, `flags` and entries of `entsize`, a literal pointer `pointer` bytes wide, appended to `out`: the name
alone when its convention opens it so, else the name and the first type word that classifies it so, alone or with
the first attribute that does, and every attribute that states what it carries of `flags` and `attributes`. a section in
a group is refused, as mach-o holds none

### coff_header

```mach
pub fun coff_header(out: *std.collections.vector.Vector[u8], n: *mink.format.contract.Naming, d: *masc.format.dialect.Sections, name: View, kind: *mink.model.section.Kind, flags: mink.model.section.Flags, entsize: u64, group: opt[View], rule: *mink.model.group.Rule, unique: opt[str], number: u64) err[Unwritten]
```

the `.section` line that reads back, under coff's naming `n` and the dialect's sections `d`, to a section named
`name` of `kind`, `flags` and entries of `entsize`, under the selection of `rule`, nil for none, appended to `out`.
`group` signs the comdat group the selection keeps a copy of, or names the leader for an associative rule, and is none
for a selection the section's own symbol leads. an element size, which no coff header states, is refused but
for a function table's, and so is a rule no selection word states. `unique`, the dialect's word for it, and `number`
open it apart from the others of its name, none for a section that needs no number

### named_section

```mach
pub fun named_section(m: *masc.asm.model.Assembler, args: *masc.asm.model.Args) err[masc.core.diagnostic.Diagnostic]
```

the section the dialect's directive at the row's parameter enters by its own name, as `.text`, opened as that name's
convention states

### keyed

```mach
pub fun keyed(kind: *mink.model.section.Kind) opt[*Keyed]
```

the keyed directive that enters a section of `kind`, none for a kind none enters

### binding_directive

```mach
pub fun binding_directive(b: *mink.model.symbol.Binding) opt[str]
```

the directive that gives a symbol binding `b`, the first row that does, none when none does

### search_directive

```mach
pub fun search_directive(s: *mink.model.symbol.Search) opt[str]
```

the directive that makes a symbol a weak external searched for as `s`, the first row that does, none when none does

### visibility_directive

```mach
pub fun visibility_directive(v: *mink.model.symbol.Visibility) opt[str]
```

the directive that gives a symbol visibility `v`, the first row that does, none when none does

### type_spelling

```mach
pub fun type_spelling(kind: *mink.model.symbol.Kind) opt[str]
```

the `.type` spelling of symbol kind `kind`, the first that names it, none when none does

### integers

```mach
pub fun integers(m: *masc.asm.model.Assembler, args: *masc.asm.model.Args) err[masc.core.diagnostic.Diagnostic]
```

each value of an integer data directive at the row's width, which the set states

### symbols

```mach
pub fun symbols(d: *masc.format.dialect.Dialect) *masc.asm.model.Layer
```

the layer of the rows dialect `d` states a symbol's kind and size by, nil for one that states neither

### coff_class

```mach
pub fun coff_class(b: *mink.model.symbol.Binding) u64
```

the coff storage class of a symbol of binding `b`

### begin

```mach
pub fun begin(m: *masc.asm.model.Assembler) err[masc.build.refusal.Refusal]
```

the assembly started in the section the dialect starts in, as `.text` on elf and `__TEXT,__text` on mach-o, opened as its convention states when something is first written to it, a label is placed
in it or a directive names it, so a source whose first statement is a `.section` holds no empty starting section

### kind_directive

```mach
pub fun kind_directive(n: *mink.format.contract.Naming, d: *masc.format.dialect.Sections, kind: *mink.model.section.Kind, flags: mink.model.section.Flags, entsize: u64) opt[*masc.format.dialect.Named]
```

the directive of the dialect's sections `d` that enters a nameless section of `kind`, `flags` and entries of
`entsize` by its key alone under the object format's naming `n`: the first that enters a section by a name whose
convention opens it so, none when none does. the section read back is named as the directive's row names it, and
collected as the format collects one in no group, which the caller holds its own to

### format_name

```mach
pub fun format_name(n: *mink.format.contract.Naming, kind: *mink.model.section.Kind, entsize: u64) opt[View]
```

the name the object format gives a nameless section of `kind` and entries of `entsize` when it writes the object, none
for a key the format has no name for

