[masc](../README.md) / [format](README.md) / **dialect**

# masc.format.dialect

the assembly dialect of each object format and architecture, the format facts masc owns

masc builds mink's neutral object and never a format of its own, and a
format's facts are mink's, but for the ones its assembly dialect states and
not the format: the spelling that starts the names an assembler keeps out
of the format's symbol table, as elf's `.L`, and the way `.section` opens a
section apart from another of the same name, as elf's `unique` and coff's
NODUPLICATES selection, and whether
its text states sections at all or the one module the format builds, as
spir-v and wasm text do (`masc.core.stream.Module`), and how its text
states a section: the grammar of its `.section`, the words and letters that
grammar spells a section's type and flags by, the directives that enter a
section by its own name and the section an assembly starts in, and the
section its text states an object's bridges in, as arm64ec's `.hybmp$x`. a dialect is
a format's, or one architecture's of it where it is spelled apart, as
coff's `.L` on x86-64 and `L` on i386. the
assembler is given the dialect, the builder listing and the disassembler
write text it reads back alike, and the command line takes it from the
format it writes or reads.

Source: [`src/format/dialect.mach`](../../../src/format/dialect.mach)

Uses types from [`masc.core.stream`](../core/stream.md).

| Type | | |
| :--- | :--- | :--- |
| [`Form`](#form) | `tag` | the grammar of a dialect's `.section`, after the section's name |
| [`Named`](#named) | `rec` | a directive that enters a section by its own name, which then takes the format's convention for that name |
| [`Nameds`](#nameds) | `rec` | named directives as a pointer to rows and a count |
| [`Letter`](#letter) | `rec` | a letter of a coff `.section` flag string and what it states: a content word of the format's naming, flags it sets and flags it clears of a section's neutral flags, which start allocated |
| [`Letters`](#letters) | `rec` | letters as a pointer to rows and a count |
| [`Selection`](#selection) | `rec` | a comdat selection word of a coff `.section` and the group rule it keeps |
| [`Selections`](#selections) | `rec` | selections as a pointer to rows and a count |
| [`Attribute`](#attribute) | `rec` | an attribute word of a mach-o `.section` and what it states of the section |
| [`Attributes`](#attributes) | `rec` | attributes as a pointer to rows and a count |
| [`Words`](#words) | `rec` | type words as a pointer to words and a count |
| [`Unit`](#unit) | `tag` | what the alignment operand of a common storage directive counts |
| [`Sections`](#sections) | `rec` | how a dialect's text states a section |
| [`Lone`](#lone) | `rec` | how a format's objects hold a section under a comdat selection that no symbol but the section's own leads, as mingw compilers write `.pdata$name` and `.xdata$name` |
| [`Bridges`](#bridges) | `rec` | how a dialect's text states an object's bridges: under `.section` of the section's name, each a `.symidx` of the symbol served, a `.symidx` of its thunk and the four-byte type word of its role, which mink's coff bridging pairs with the role |
| [`Symbols`](#symbols) | `tag` | how a dialect's text states a symbol's kind and size, which is what its format holds of them |
| [`Copies`](#copies) | `tag` | where a format holds the copies of a merged definition (mink.model.merged) |
| [`CopySections`](#copysections) | `rec` | the sections of a format whose copies are atoms, by what they hold, each a `segment,section` name |
| [`Leading`](#leading) | `rec` | how a dialect states a section by its leader, the first symbol in the symbol table placed in it, its attributes followed by a selection and the leader's name, as coff's `one_only, name` |
| [`Unstated`](#unstated) | `rec` | a kind of fact the format's reader keeps of an object that the dialect's text states nothing of |
| [`Unstateds`](#unstateds) | `rec` | the kinds of fact a dialect's text states nothing of, in the order they are told |
| [`Versioned`](#versioned) | `rec` | how the objects of a format state that an older command holds the version of the system they are built for |
| [`Marking`](#marking) | `rec` | a directive that marks a symbol by bits of the format's own, which the neutral symbol has no field for |
| [`Markings`](#markings) | `rec` | markings as a pointer to rows and a count, and the fact a format's neutral object holds a symbol's bits by |
| [`Region`](#region) | `rec` | a kind of data a region of a section holds among its code |
| [`Regions`](#regions) | `rec` | how a dialect states a region of data in a section, as two directives around it, none where `len` is zero |
| [`Hint`](#hint) | `rec` | what a few instructions a link may shorten together form |
| [`Hints`](#hints) | `rec` | how a dialect states a linker hint, none where `len` is zero |
| [`Dialect`](#dialect) | `rec` | the assembly dialect of a format, for one architecture or every one |

| Functions | |
| :--- | :--- |
| [`macho_mapped`](#macho_mapped) | the neutral flags a mach-o section of the segment `name` names holds before its attributes: allocated, and writable in a segment its layout maps writable, the writability mink's reader takes from the segment |
| [`unit_operand`](#unit_operand) | the alignment operand that states a boundary of `align` bytes, a power of two, in unit `u` |
| [`states_version`](#states_version) | whether a directive can state the version `v`, as clang takes none whose major number is zero |
| [`region_named`](#region_named) | the kind of region the dialect `d` states by `word`, empty for none written, nil for a word it has none by |
| [`region_coded`](#region_coded) | the kind of region the dialect `d` states whose number is `code`, nil for none |
| [`takes_hints`](#takes_hints) | whether the dialect `d` states linker hints in an object of architecture `a` |
| [`hint_named`](#hint_named) | the kind of hint the dialect `d` states by `word`, nil for a word it has none by |
| [`hint_coded`](#hint_coded) | the kind of hint the dialect `d` states whose number is `code`, nil for none |
| [`marking_of`](#marking_of) | the marking of the dialect `d` a directive `name` states on architecture `a`, nil for none |
| [`marked_by`](#marked_by) | the first marking of the dialect `d` for `a` among the bits `bits`, nil when they hold none |
| [`of`](#of) | the dialect of `f` for `a`, none for a format and architecture whose dialect masc does not state |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ELF_SECTIONS` | `Sections` | `Sections{...}` | the sections on elf, the type words and flag letters the set's and `masc.asm.core`'s |
| `MACHO_SECTIONS` | `Sections` | `Sections{...}` | the sections on mach-o, each named as a segment and a section |
| `COFF_SECTIONS` | `Sections` | `Sections{...}` | the sections on coff, entered by the elf names, and kept whatever reaches them but as a selection states, as a linker drops only COMDATs |
| `MACHO_COALESCED` | `str` | `"coalesced"` | the mach-o section type word of a section of coalesced definitions (mach-o/loader.h, S_COALESCED) |
| `MACHO_COPIES` | `CopySections` | `CopySections{...}` | the sections mach-o holds coalesced definitions in, which ld64 names for each segment and its holdings |
| `UNKNOWN_FACT` | `Unstated` | `Unstated{...}` | what a fact of a dialect that names those its text leaves out is called when it is of no kind the dialect names |
| `MAPPING_SYMBOL` | `Unstated` | `Unstated{...}` | what a mapping symbol is called where its pair does not expect one, so the text leaves it out for good |
| `PLATFORM_VERSION` | `Unstated` | `Unstated{...}` | what the neutral object holds in a field of its own that the text of a dialect that names those it leaves out has no line for, so their keys are none: the versions of the system and of the SDK the object was built for |
| `SDK_VERSION` | `Unstated` | `Unstated{...}` |  |
| `WEAK_DEF_CAN_BE_HIDDEN` | `str` | `".weak_def_can_be_hidden"` |  |
| `VARIANT_PCS` | `str` | `".variant_pcs"` |  |
| `VARIANT_CC` | `str` | `".variant_cc"` |  |
| `DATA_REGION` | `str` | `".data_region"` |  |
| `END_DATA_REGION` | `str` | `".end_data_region"` |  |
| `HINT_MOST` | `usize` | `3` | the most instructions a kind of hint names |
| `LOH` | `str` | `".loh"` |  |
| `ELF` | `Dialect` | `Dialect{...}` | elf: `.L` local symbol names |
| `COFF_X86_64` | `Dialect` | `Dialect{...}` | coff for x86-64, aarch64 and arm64ec: `.L` private names, `.comm` aligned by a power of two as the gnu assembler's pe `.comm` is ("Using as", `.comm`), and sections stated by their leader |
| `COFF_AARCH64` | `Dialect` | `Dialect{...}` |  |
| `COFF_ARM64EC` | `Dialect` | `Dialect{...}` |  |
| `COFF_X86` | `Dialect` | `Dialect{...}` | coff for i386: `L` private names, `.comm` aligned by a power of two, and sections stated by their leader |
| `MACHO` | `Dialect` | `Dialect{...}` | mach-o: `L` private names, common storage aligned by a power of two, and no unique sections |
| `SPIRV` | `Dialect` | `Dialect{...}` | a spir-v module: no labels or sections a source names, so the `.L` of the syntax's anonymous labels and no unique sections, and the text a module's instruction stream |
| `WASM` | `Dialect` | `Dialect{...}` | a wasm module: no labels or sections a module's text names, so the `.L` of the syntax's anonymous labels and no unique sections, and the text a module's fields |

## Types

### Form

```mach
pub tag Form: u8 {
    elf;
    macho;
    coff;
}
```

the grammar of a dialect's `.section`, after the section's name

| Case | Payload | |
| :--- | :--- | :--- |
| `elf` |  | `"flags", @type, entsize, linked, signature, comdat, unique, number` |
| `macho` |  | the name as `segment,section`, then `type, attribute+attribute` |
| `coff` |  | `"flags", selection, symbol, unique, number`, no symbol where the section's own leads the selection |

### Named

```mach
pub rec Named {
    directive: str;
    name:      str;
}
```

a directive that enters a section by its own name, which then takes the format's convention for that name

| Field | Type | |
| :--- | :--- | :--- |
| `directive` | `str` | the directive, its dot included |
| `name` | `str` | the section's name, as the object holds it |

### Nameds

```mach
pub rec Nameds {
    at:  *Named;
    len: u32;
}
```

named directives as a pointer to rows and a count

### Letter

```mach
pub rec Letter {
    letter: u8;
    type:   str;
    sets:   mink.model.section.Flags;
    clears: mink.model.section.Flags;
}
```

a letter of a coff `.section` flag string and what it states: a content
word of the format's naming, flags it sets and flags it clears of a section's neutral flags, which start allocated

| Field | Type | |
| :--- | :--- | :--- |
| `letter` | `u8` | the letter |
| `type` | `str` | the content word it states, as mink's coff naming reads it, nil for none |
| `sets` | `mink.model.section.Flags` | the neutral flags it sets |
| `clears` | `mink.model.section.Flags` | the neutral flags it clears |

### Letters

```mach
pub rec Letters {
    at:  *Letter;
    len: u32;
}
```

letters as a pointer to rows and a count

### Selection

```mach
pub rec Selection {
    word: str;
    rule: *mink.model.group.Rule;
}
```

a comdat selection word of a coff `.section` and the group rule it keeps

### Selections

```mach
pub rec Selections {
    at:  *Selection;
    len: u32;
}
```

selections as a pointer to rows and a count

### Attribute

```mach
pub rec Attribute {
    word:    str;
    sets:    mink.model.section.Flags;
    clears:  mink.model.section.Flags;
    carried: bool;
}
```

an attribute word of a mach-o `.section` and what it states of the section

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `str` | the word |
| `sets` | `mink.model.section.Flags` | the neutral flags it sets of a section's, which start allocated |
| `clears` | `mink.model.section.Flags` | the neutral flags it clears |
| `carried` | `bool` | whether the section carries the flags it sets whatever its kind, where any other attribute's flags classify the section with its type word and are its kind's |

### Attributes

```mach
pub rec Attributes {
    at:  *Attribute;
    len: u32;
}
```

attributes as a pointer to rows and a count

### Words

```mach
pub rec Words {
    at:  *str;
    len: u32;
}
```

type words as a pointer to words and a count

### Unit

```mach
pub tag Unit: u8 {
    bytes;
    power;
}
```

what the alignment operand of a common storage directive counts

| Case | Payload | |
| :--- | :--- | :--- |
| `bytes` |  | the boundary itself, so 16 is a boundary of 16 bytes |
| `power` |  | the power of two of the boundary, so 4 is a boundary of 16 bytes |

### Sections

```mach
pub rec Sections {
    form:       Form;
    start:      str;
    zeroed:     str;
    named:      Nameds;
    types:      Words;
    letters:    Letters;
    selections: Selections;
    attributes: Attributes;
    plain:      fun(*mink.model.section.Kind, View) *mink.model.section.Disposition;
    lone:       *Lone;
}
```

how a dialect's text states a section

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `Form` | the grammar of its `.section` |
| `start` | `str` | the name of the section an assembly starts in |
| `zeroed` | `str` | the name of the section local common storage is reserved in, as `.lcomm` reserves it |
| `named` | `Nameds` | the directives that enter a section by its own name |
| `types` | `Words` | the type words its `.section` spells, as the format's naming reads them, for a form that spells one by a word. elf's are the set's, after its type prefix |
| `letters` | `Letters` | the letters of its flag string, for a form whose letters are the dialect's |
| `selections` | `Selections` | its comdat selection words, for a form that states one |
| `attributes` | `Attributes` | the attribute words its `.section` reads after the type, each stating only flags that classify the section with its type word |
| `plain` | `fun(*mink.model.section.Kind, View) *mink.model.section.Disposition` | how garbage collection treats a section of a kind and name in no group, as the format's reader reads one |
| `lone` | `*Lone` | how the format's objects hold a section whose own symbol leads its selection, nil for a format of none |

### Lone

```mach
pub rec Lone {
    key:         u32;
    disposition: fun(*mink.model.section.Kind, *mink.model.group.Rule) opt[*mink.model.section.Disposition];
    code:        fun(*mink.model.group.Rule) opt[u8];
    rule:        fun(u8) opt[*mink.model.group.Rule];
}
```

how a format's objects hold a section under a comdat selection that no symbol but the section's own leads, as mingw
compilers write `.pdata$name` and `.xdata$name`. it names no copy, so the neutral object holds the section in no group
and the selection as a fact of the format

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u32` | the key of the fact, whose value is the section's index in the high word and the selection's code in the low |
| `disposition` | `fun(*mink.model.section.Kind, *mink.model.group.Rule) opt[*mink.model.section.Disposition]` | how garbage collection treats such a section of a kind under a rule, as the format's reader reads one, none for a section that needs a symbol to lead it |
| `code` | `fun(*mink.model.group.Rule) opt[u8]` | the code of the selection that states a rule, none for a rule the format has no selection for |
| `rule` | `fun(u8) opt[*mink.model.group.Rule]` | the rule the selection of a code states, none for a code of none |

### Bridges

```mach
pub rec Bridges {
    section: str;
}
```

how a dialect's text states an object's bridges: under `.section` of the section's name, each a `.symidx` of the
symbol served, a `.symidx` of its thunk and the four-byte type word of its role, which mink's coff bridging pairs
with the role. the section is no section of the object, as the format lays it out of the bridges itself

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `str` | the section's name |

### Symbols

```mach
pub tag Symbols: u8 {
    typed;
    defined;
    none;
}
```

how a dialect's text states a symbol's kind and size, which is what its format holds of them

| Case | Payload | |
| :--- | :--- | :--- |
| `typed` |  | `.type name, @kind` and `.size name, size`, as elf's |
| `defined` |  | `.def name`, `.scl class`, `.type type` and `.endef`, a symbol's class and whether it is a function and never its size, which coff holds none of |
| `none` |  | neither, as mach-o's, which holds no symbol's kind or size |

### Copies

```mach
pub tag Copies: u8 {
    none;
    groups;
    atoms: *CopySections;
}
```

where a format holds the copies of a merged definition (mink.model.merged)

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it holds none, as a spir-v module, which links no copies |
| `groups` |  | each copy is sections of its own in a group signed by its copy signature |
| `atoms` | `*CopySections` | each copy is atoms of the sections it names, cut at each symbol, the copy's symbol a weak definition, as mach-o, which has no groups |

### CopySections

```mach
pub rec CopySections {
    type:     str;
    mapped:   fun(Bytes) mink.model.section.Flags;
    text:     str;
    constant: str;
    relro:    str;
    data:     str;
}
```

the sections of a format whose copies are atoms, by what they hold, each a `segment,section` name

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `str` | the type word each is written by |
| `mapped` | `fun(Bytes) mink.model.section.Flags` | the flags a section of a name maps with before its attributes, as the format's reader derives them |
| `text` | `str` | code |
| `constant` | `str` | read-only data with no relocation the loader applies |
| `relro` | `str` | read-only data the loader relocates |
| `data` | `str` | writable data |

### Leading

```mach
pub rec Leading {
    rule:  *mink.model.group.Rule;
    alone: fun(*mink.model.section.Kind, mink.model.section.Flags, *mink.model.section.Disposition) bool;
}
```

how a dialect states a section by its leader, the first symbol in the symbol table placed in it, its attributes
followed by a selection and the leader's name, as coff's `one_only, name`. it is the COMDAT a coff object holds a
section in no group by where a link drops it unless something reaches it, the first of its name or not. it names no
copy: mink reads the file back as a section in no group, and the assembler reads the text as a group of the rule signed
by the symbol, which mink writes as the same COMDAT

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `*mink.model.group.Rule` | the rule whose selection the attributes are followed by, then the leader |
| `alone` | `fun(*mink.model.section.Kind, mink.model.section.Flags, *mink.model.section.Disposition) bool` | whether the format's writer makes a section of a kind, flags and disposition a COMDAT of its own by its leader, whatever other section has its name |

### Unstated

```mach
pub rec Unstated {
    key:       u32;
    one:       str;
    many:      str;
    leftover:  bool;
    sectioned: bool;
}
```

a kind of fact the format's reader keeps of an object that the dialect's text states nothing of

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u32` | the kind's key among the format's facts |
| `one` | `str` | what one of the kind is called |
| `many` | `str` | what several are called |
| `leftover` | `bool` | a fact of the kind holds the bits no trait row maps, so one whose bytes are all zero leaves nothing out |
| `sectioned` | `bool` | a fact of the kind names a section in the high word of its value, so one of a section the assembler makes again (`Unstateds.made`) leaves nothing out |

### Unstateds

```mach
pub rec Unstateds {
    at:    *Unstated;
    len:   usize;
    made:  *u32;
    mades: usize;
}
```

the kinds of fact a dialect's text states nothing of, in the order they are told

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Unstated` | the kinds |
| `len` | `usize` | how many there are |
| `made` | `*u32` | the keys of the facts that name, as their value, a section the assembler makes again from the object's traits, as elf's GNU property note. such a fact leaves nothing out |
| `mades` | `usize` | how many keys there are |

### Versioned

```mach
pub rec Versioned {
    kind:    Unstated;
    command: u64;
}
```

how the objects of a format state that an older command holds the version of the system they are built for

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Unstated` | the kind of fact that states it |
| `command` | `u64` | the fact's value, the number of the older command |

### Marking

```mach
pub rec Marking {
    directive:  str;
    arch:       *mink.catalog.arch.Arch;
    bits:       u64;
    binding:    *mink.model.symbol.Binding;
    definition: bool;
}
```

a directive that marks a symbol by bits of the format's own, which the neutral symbol has no field for

| Field | Type | |
| :--- | :--- | :--- |
| `directive` | `str` | the directive, whose one operand is the symbol |
| `arch` | `*mink.catalog.arch.Arch` | the architecture whose objects hold it, nil for every one of the format |
| `bits` | `u64` | the bits that state it |
| `binding` | `*mink.model.symbol.Binding` | what a global symbol marked so binds as, nil for one that binds as declared |
| `definition` | `bool` | whether it states something of a definition other objects see and of no other symbol |

### Markings

```mach
pub rec Markings {
    at:    *Marking;
    len:   u32;
    key:   u32;
    shift: u64;
}
```

markings as a pointer to rows and a count, and the fact a format's neutral object holds a symbol's bits by

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u32` | the kind of fact |
| `shift` | `u64` | how many low bits of its value hold the bits, the symbol's index above them |

### Region

```mach
pub rec Region {
    word: str;
    code: u16;
}
```

a kind of data a region of a section holds among its code

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `str` | the word that states it, empty for the kind a region with no word has |
| `code` | `u16` | the number the format's entry states it by |

### Regions

```mach
pub rec Regions {
    begin: str;
    end:   str;
    at:    *Region;
    len:   u32;
    key:   u32;
}
```

how a dialect states a region of data in a section, as two directives around it, none where `len` is zero

| Field | Type | |
| :--- | :--- | :--- |
| `begin` | `str` | the directive that begins one, its kind's word after it |
| `end` | `str` | the directive that ends it |
| `at` | `*Region` | the kinds, as a pointer to rows and a count |
| `key` | `u32` | the kind of fact a neutral object holds one by, its section's index in the high word of the value and its start in the low, its length and kind the data as two little endian halfwords |

### Hint

```mach
pub rec Hint {
    word:   str;
    code:   u64;
    places: u32;
}
```

what a few instructions a link may shorten together form

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `str` | the word that states it |
| `code` | `u64` | the number the format states it by |
| `places` | `u32` | how many instructions it names, `HINT_MOST` at most |

### Hints

```mach
pub rec Hints {
    directive: str;
    arch:      *mink.catalog.arch.Arch;
    at:        *Hint;
    len:       u32;
    key:       u32;
}
```

how a dialect states a linker hint, none where `len` is zero

| Field | Type | |
| :--- | :--- | :--- |
| `directive` | `str` | the directive, followed by a kind's word and the labels before the instructions |
| `arch` | `*mink.catalog.arch.Arch` | the architecture whose instructions the kinds are of |
| `at` | `*Hint` | the kinds, as a pointer to rows and a count |
| `key` | `u32` | the kind of fact a neutral object holds one by, its value the number of the hint's kind and its data the places of the instructions, a section's index and an offset in it each, as two little endian words |

### Dialect

```mach
pub rec Dialect {
    format:    *mink.catalog.format.Format;
    arch:      *mink.catalog.arch.Arch;
    private:   str;
    temporary: str;
    local:     str;
    weak:      *mink.model.symbol.Search;
    unique:    str;
    leading:   *Leading;
    module:    *masc.core.stream.Module;
    sections:  *Sections;
    bridges:   *Bridges;
    symbols:   Symbols;
    commons:   *mink.model.symbol.Kind;
    comm:      Unit;
    lcomm:     Unit;
    copies:    Copies;
    sectioned: opt[u32];
    versioned: *Versioned;
    markings:  Markings;
    regions:   Regions;
    hints:     Hints;
    unstated:  Unstateds;
}
```

the assembly dialect of a format, for one architecture or every one

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*mink.catalog.format.Format` | the format |
| `arch` | `*mink.catalog.arch.Arch` | the architecture whose dialect it is, nil for every architecture of the format no row names |
| `private` | `str` | the spelling that starts the names an assembler keeps out of its symbol table |
| `temporary` | `str` | the stem of the labels the assembler makes with no name, their number following, which starts with `private`, as `.Ltmp` |
| `local` | `str` | the directive that binds a symbol locally, nil for a dialect whose text binds a symbol locally by binding it no other way, as coff's and mach-o's |
| `weak` | `*mink.model.symbol.Search` | the search a bare weak symbol takes, nil for a dialect whose weak symbol is a definition. coff has no weak definition, a weak external naming a fallback and a search, so a bare weak symbol is made one searched for this way whose fallback is `.weak.<name>.default.<object>`, an external symbol the definition moves to, named after the object (`build.name_object`) |
| `unique` | `str` | the word that opens a section apart from every other of its name, which `.section` ends in with a number after it, re-entering the section by its name and number, as `unique, 1`. nil for a dialect that keeps no two sections of one name apart |
| `leading` | `*Leading` | how `.section` states a section by its leader, nil for a dialect that states none so |
| `module` | `*masc.core.stream.Module` | how the text states an object of the format as the one module the format builds from it, where the text states no section, nil for a dialect whose text states sections |
| `sections` | `*Sections` | how its text states a section |
| `bridges` | `*Bridges` | how its text states the object's bridges, nil for a dialect whose objects carry none |
| `symbols` | `Symbols` | how its text states a symbol's kind and size |
| `commons` | `*mink.model.symbol.Kind` | the kind of a common symbol that states none |
| `comm` | `Unit` | what the alignment operand of its `.comm` counts |
| `lcomm` | `Unit` | what the alignment operand of its `.lcomm` counts |
| `copies` | `Copies` | where its objects hold the copies of a merged definition |
| `sectioned` | `opt[u32]` | the key of the fact by which the format's reader states that a relocation's record names its target's section and not the symbol there, the relocation's index its value, as mach-o's local records do. none for a format whose records always name a symbol |
| `versioned` | `*Versioned` | how its objects state the version of the system they are built for by an older command, nil for a dialect whose text states no such version |
| `markings` | `Markings` | the directives that mark a symbol by bits of the format's own, none for a dialect with none |
| `regions` | `Regions` | how its text states a region of data in a section, none for a dialect that states none |
| `hints` | `Hints` | how its text states a linker hint, none for a dialect that states none |
| `unstated` | `Unstateds` | the kinds of fact its text states nothing of, none for a dialect that does not name them |

## Functions

### macho_mapped

```mach
pub fun macho_mapped(name: Bytes) mink.model.section.Flags
```

the neutral flags a mach-o section of the segment `name` names holds before its attributes: allocated, and writable
in a segment its layout maps writable, the writability mink's reader takes from the segment. code is stated by the
pure instructions attribute alone, so a section of a code segment no name row classifies is read-only data

### unit_operand

```mach
pub fun unit_operand(u: Unit, align: u64) u64
```

the alignment operand that states a boundary of `align` bytes, a power of two, in unit `u`

| Parameter | |
| :--- | :--- |
| `u` | what the operand counts |
| `align` | the boundary in bytes |
| **returns** | the operand's value |

### states_version

```mach
pub fun states_version(v: mink.catalog.os.Version) bool
```

whether a directive can state the version `v`, as clang takes none whose major number is zero

### region_named

```mach
pub fun region_named(d: *Dialect, word: View) *Region
```

the kind of region the dialect `d` states by `word`, empty for none written, nil for a word it has none by

### region_coded

```mach
pub fun region_coded(d: *Dialect, code: u16) *Region
```

the kind of region the dialect `d` states whose number is `code`, nil for none

### takes_hints

```mach
pub fun takes_hints(d: *Dialect, a: *mink.catalog.arch.Arch) bool
```

whether the dialect `d` states linker hints in an object of architecture `a`

### hint_named

```mach
pub fun hint_named(d: *Dialect, word: View) *Hint
```

the kind of hint the dialect `d` states by `word`, nil for a word it has none by

### hint_coded

```mach
pub fun hint_coded(d: *Dialect, code: u64) *Hint
```

the kind of hint the dialect `d` states whose number is `code`, nil for none

### marking_of

```mach
pub fun marking_of(d: *Dialect, a: *mink.catalog.arch.Arch, name: str) *Marking
```

the marking of the dialect `d` a directive `name` states on architecture `a`, nil for none

### marked_by

```mach
pub fun marked_by(d: *Dialect, a: *mink.catalog.arch.Arch, bits: u64) *Marking
```

the first marking of the dialect `d` for `a` among the bits `bits`, nil when they hold none

### of

```mach
pub fun of(f: *mink.catalog.format.Format, a: *mink.catalog.arch.Arch) opt[*Dialect]
```

the dialect of `f` for `a`, none for a format and architecture whose dialect masc does not state

