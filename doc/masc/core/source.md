[masc](../README.md) / [core](README.md) / **source**

# masc.core.source

the facts of the source dialect of a set's targets, which every syntax of the set shares

how `.align` reads its operand, the integer data directives and their
widths, and the directives that edit what the statements after them are
read under, state traits of the object or state an instruction by its
encoding, each a row of a name, its operands and its edit. a dialect's
directives are data: the assembler reads every row the same way, and the
listing and the disassembler restate a statement's view, state and syntax
by the rows that make it, so a dialect is added by its rows alone. a
dialect that states none of a kind has its NO_ row.

Source: [`src/core/source.mach`](../../../src/core/source.mach)

Uses types from [`masc.core.extension`](extension.md), [`masc.core.inst`](inst.md), [`masc.core.mode`](mode.md), [`masc.core.operand`](operand.md), [`masc.core.requirement`](requirement.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`AlignBy`](#alignby) | `def` | how `.align` reads its operand, per target |
| [`Width`](#width) | `rec` | an integer data directive and the width of each value it writes, as `.word`, whose width differs per target |
| [`Widths`](#widths) | `rec` | widths as a pointer to static rows and a count |
| [`Format`](#format) | `rec` | a format of the source dialect's instruction directive, as risc-v's `.insn r`: an encoding the source states field by field, which is no row of the set's catalog, and which the builder writes as an instruction of its own kind |
| [`Formats`](#formats) | `rec` | formats as a pointer to static rows and a count |
| [`Length`](#length) | `def` | the length in bytes the `len` bytes at `data`, the start of an encoding, state by a set's length encoding under the context they are read in, 0 when they state none a raw form takes, as risc-v's reserved encodings longer than 64 bits |
| [`Insns`](#insns) | `rec` | what the instruction directive of a source dialect reads, as risc-v's `.insn` |
| [`Takes`](#takes) | `def` | what a directive reads after its name and its word |
| [`Shape`](#shape) | `rec` | the operands of a directive |
| [`Edit`](#edit) | `tag` | what a directive does to the statements after it, or to the object |
| [`Directive`](#directive) | `rec` | a directive of the source dialect by its name, its operands and its edit, the one row a statement of it reads by |
| [`Directives`](#directives) | `rec` | directives as a pointer to static rows and a count, at most MAX_DIRECTIVES |
| [`Source`](#source) | `rec` | the facts of the source dialect of a set's targets, which every syntax of the set shares |
| [`Entered`](#entered) | `def` | the state an instruction enters, none for one that enters none |
| [`Skip`](#skip) | `def` | the length of the comment, string or character constant that starts at `at` in the `len` bytes of `text`, 0 where none starts there |
| [`Widens`](#widens) | `def` | the extensions an instruction widens the selection in force by, static, the empty list for none |

| Functions | |
| :--- | :--- |
| [`plain_width`](#plain_width) | the directive of `widths` that writes data of `width` bytes of the width's own kind, none when the dialect has none |
| [`bit`](#bit) | the bit of directive `i` in a mask of the narrowings in force |
| [`insns`](#insns-1) | the instructions the dialect states by their encoding: those of its raw directive, none for a dialect with none |
| [`push_of`](#push_of) | the directive of `ds` that saves what is in force, none for a dialect with no stack |
| [`mode_directive`](#mode_directive) | the directive of `ds` that sets mode `m` to value `v`, none when it has none |
| [`pop_of`](#pop_of) | the directive of `ds` that restores what its push saved, none for a dialect with no stack |
| [`restate_of`](#restate_of) | the directive of `ds` that restates the selection, the first, which a listing restates it by, none for a dialect with none |
| [`raw_of`](#raw_of) | the directive of `ds` that states an instruction by its encoding, none for a dialect with none |
| [`raw_form`](#raw_form) | the raw form of `insns` for encodings of `length` bytes, which states one by a lone unsigned immediate of its width, nil when it has none |
| [`attribute_of`](#attribute_of) | the directive of `ds` that states traits by attribute tag, none for a dialect with none |
| [`state_of`](#state_of) | the directive of `ds` that sets axis `axis` to value `value`, none for a dialect with none |
| [`spell`](#spell) | directive `d` spelled as a statement starts, its name and its word, onto `out` |
| [`entering`](#entering) | the values of the axes after `ins`, of a dialect `source`, runs under `values` |
| [`axis_directive`](#axis_directive) | the index of the directive of `ds` that sets axis `axis` to `value`, none when it has none |
| [`closing`](#closing) | the offset in the `len` bytes of `text` of the `}` that closes a braced block of `source`'s text, as an inline block's body is closed, the block's `{` just before `text` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ALIGN_BYTES` | `AlignBy` | `0` |  |
| `ALIGN_POWER` | `AlignBy` | `1` |  |
| `NO_INSNS` | `Insns` | `Insns{...}` | the instructions of a dialect that states none by its encoding |
| `TAKES_NOTHING` | `Takes` | `0` |  |
| `TAKES_SELECTION` | `Takes` | `1` |  |
| `TAKES_ATTRIBUTE` | `Takes` | `2` |  |
| `TAKES_ENCODING` | `Takes` | `3` |  |
| `TAKES_EXTENSION` | `Takes` | `4` |  |
| `TAKES_SYMBOL` | `Takes` | `5` |  |
| `NO_DIRECTIVES` | `Directives` | `Directives{...}` | the directives of a dialect that states none |
| `MAX_DIRECTIVES` | `u32` | `64` | the most directives a dialect states, so the narrowings in force are one bit each of a mask by the row's index |

## Types

### AlignBy

```mach
pub def AlignBy: u8
```

how `.align` reads its operand, per target

| Field | Type | |
| :--- | :--- | :--- |
| `ALIGN_BYTES` |  | a boundary in bytes, as on x86 |
| `ALIGN_POWER` |  | a power of two, as on risc-v and aarch64 |

### Width

```mach
pub rec Width {
    name:  str;
    width: u8;
    kind:  masc.core.operand.FixupKind;
}
```

an integer data directive and the width of each value it writes, as `.word`, whose width differs per target

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the directive, its leading dot included |
| `width` | `u8` | its width in bytes, 1 to fixup.MAX_WIDTH |
| `kind` | `masc.core.operand.FixupKind` | the fixup kind its symbol is relocated by, operand.NO_FIXUP for the width's own, as risc-v's `.dtpreldword` is a thread-local variable's offset in its module's block. the set's syntax spells the kind on a datum of the width |

### Widths

```mach
pub rec Widths {
    at:  *Width;
    len: u32;
}
```

widths as a pointer to static rows and a count

### Format

```mach
pub rec Format {
    template: str;
    row:      *masc.core.row.Row;
    length:   u8;
}
```

a format of the source dialect's instruction directive, as risc-v's `.insn r`: an encoding the source states field by
field, which is no row of the set's catalog, and which the builder writes as an instruction of its own kind

| Field | Type | |
| :--- | :--- | :--- |
| `template` | `str` | its text after the directive in the syntax's template language, its name first, as `r <0>, <1>, <2>, <3>, <4>, <5>`, or a raw form's length, as `4, <0>`, or for a raw form its encoding alone, as aarch64's `.inst` spells it, `<0>` |
| `row` | `*masc.core.row.Row` | its operands and encoding over the codec's field kinds. nothing states what such an encoding does, so its effect is the set's opaque one, which may read and write every register, memory and control, and its constant-time class is dependent |
| `length` | `u8` | for a raw form, whose one operand is the whole encoding, the length that encoding has by the set's length encoding (`Insns.length`), and 0 for a format of fields. the disassembler states an encoding no statement reads back to by the raw form of its length (`raw_form`) |

### Formats

```mach
pub rec Formats {
    at:  *Format;
    len: u32;
}
```

formats as a pointer to static rows and a count

### Length

```mach
pub def Length: fun(*masc.core.state.Context, *u8, usize) usize
```

the length in bytes the `len` bytes at `data`, the start of an encoding, state by a set's length encoding under the
context they are read in, 0 when they state none a raw form takes, as risc-v's reserved encodings longer than 64 bits

### Insns

```mach
pub rec Insns {
    formats: Formats;
    length:  Length;
    listed:  bool;
}
```

what the instruction directive of a source dialect reads, as risc-v's `.insn`. a statement of it is read by whichever
one format takes its text whole, and a lone constant by the raw form of the length the set's length encoding gives it.
a raw form's encoding must state the length the form has

| Field | Type | |
| :--- | :--- | :--- |
| `formats` | `Formats` | its formats |
| `length` | `Length` | the length an encoding states, nil for a dialect with no raw form |
| `listed` | `bool` | whether a statement states several instructions, one after each comma, each read as a statement of its own, as aarch64's `.inst 0xd503201f, 0x8b020020` |

### Takes

```mach
pub def Takes: u8
```

what a directive reads after its name and its word

| Field | Type | |
| :--- | :--- | :--- |
| `TAKES_NOTHING` |  | nothing, as `.option norvc` or `.code64` |
| `TAKES_SELECTION` |  | a selection, whole in the set's selection syntax or as a list of `+name` and `-name` edits of the one in force, after a comma when the directive has a word, as `.option arch, rv64gc`, `.option arch, +zbb, -c` or aarch64's `.arch armv9-a+sve2` |
| `TAKES_ATTRIBUTE` |  | a tag by name or number, a comma and its value, a string for a text axis and a number otherwise, as `.attribute stack_align, 16` |
| `TAKES_ENCODING` |  | an instruction by its encoding in one of its edit's formats, as `.insn r 0x33, 0, 0, a0, a1, a2` |
| `TAKES_EXTENSION` |  | an extension by a name of the catalog, or `no` and one, as aarch64's `.arch_extension sve` and `.arch_extension nosve` |
| `TAKES_SYMBOL` |  | a symbol by its name, as aarch64's `.tlsdesccall var` |

### Shape

```mach
pub rec Shape {
    word:  str;
    takes: Takes;
}
```

the operands of a directive

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `str` | the word that chooses this row among the rows of its name, as `norvc` of `.option`, empty when the name says it whole, as `.code64` or `.attribute` |
| `takes` | `Takes` | what it reads after the word |

### Edit

```mach
pub tag Edit: u8 {
    narrow:  masc.core.requirement.Ids;
    widen:   masc.core.requirement.Ids;
    restate: masc.core.extension.LevelKinds;
    extend;
    state: masc.core.state.Placed;
    mode:  masc.core.mode.Setting;
    push;
    pop;
    raw:  Insns;
    mark: masc.core.operand.FixupKind;
    attribute;
}
```

what a directive does to the statements after it, or to the object

| Case | Payload | |
| :--- | :--- | :--- |
| `narrow` | `masc.core.requirement.Ids` | removes these extensions, each with every member that implies it, from the selection in force, so it stays closed, as `.option norvc` removes zca and every compressed extension with it. the narrowings in force are undone together by `pop`, a `restate` or a `widen` of what they remove |
| `widen` | `masc.core.requirement.Ids` | adds these extensions, with what they imply, to the selection in force, and lifts every narrowing in force that would take one of them away, as `.option rvc` adds c and lifts norvc |
| `restate` | `masc.core.extension.LevelKinds` | states the selection whole, naming a level of these kinds, or as edits of the one in force, with no narrowing in force over it, as aarch64's `.arch` names an architecture |
| `extend` |  | adds the extension it names to the selection in force with what it implies, or after `no` removes it with every extension that implies it, with no narrowing in force over the result, as aarch64's `.arch_extension` |
| `state` | `masc.core.state.Placed` | sets an axis the set switches within an object to a value, as x86's `.code32` sets its width |
| `mode` | `masc.core.mode.Setting` | chooses a value of an assembler mode, as `.option pic` |
| `push` |  | saves the selection, narrowings, state and modes in force |
| `pop` |  | restores the ones saved last |
| `raw` | `Insns` | states an instruction by its encoding, as `.insn` |
| `mark` | `masc.core.operand.FixupKind` | marks the place it is at for the linker by a relocation of this fixup kind naming the symbol it reads, which no bits hold, as aarch64's `.tlsdesccall var` marks the blr after it with R_AARCH64_TLSDESC_CALL (aaelf64, "Thread-local storage descriptors"). one past every byte of its section is refused |
| `attribute` |  | states a trait of the object by the object format's attribute tag (`mink.registry.attribute`), as `.attribute` |

### Directive

```mach
pub rec Directive {
    name:     str;
    operands: Shape;
    edit:     Edit;
}
```

a directive of the source dialect by its name, its operands and its edit, the one row a statement of it reads by. the
rows of one name are told apart by their words

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the directive, its leading dot included |
| `operands` | `Shape` | what it reads |
| `edit` | `Edit` | what it does |

### Directives

```mach
pub rec Directives {
    at:  *Directive;
    len: u32;
}
```

directives as a pointer to static rows and a count, at most MAX_DIRECTIVES

### Source

```mach
pub rec Source {
    comment:    str;
    separator:  u8;
    types:      str;
    align:      AlignBy;
    widths:     Widths;
    directives: Directives;
    widens:     Widens;
    entered:    Entered;
    skip:       Skip;
}
```

the facts of the source dialect of a set's targets, which every syntax of the set shares

| Field | Type | |
| :--- | :--- | :--- |
| `comment` | `str` | the text that starts a comment running to the end of its line, as `#` or `//` |
| `separator` | `u8` | the character that ends a statement within a line, as `;` |
| `types` | `str` | the characters that may prefix a type's spelling in `.type` and `.section`, as `@` or `%` |
| `align` | `AlignBy` | how `.align` reads its operand |
| `widths` | `Widths` | the integer data directives and their widths |
| `directives` | `Directives` | its directives that edit the selection, state, modes or syntax in force, or state the object's traits or an instruction by its encoding |
| `widens` | `Widens` | the extensions an instruction adds to the selection in force once it is written, as a `widen` edit adds them, as spir-v's `OpCapability Shader` and `OpExtension` widen the view the instructions after them are read under, by the assembler and the disassembler alike. the empty list for one that widens nothing. nil for a dialect whose instructions widen nothing, as every machine set's |
| `entered` | `Entered` | the state an instruction enters once it runs, as aarch64's `smstart sm` enters streaming mode, under which the assembler and the disassembler read the statements after it. none for one that enters none, and nil for a dialect whose instructions enter none |
| `skip` | `Skip` | the length of the comment, string or character constant of the dialect that starts at an offset of a text, as the dialect's reader passes it, so a reader of the text's braces or names passes it too |

### Entered

```mach
pub def Entered: fun(*masc.core.inst.Inst) opt[masc.core.state.Placed]
```

the state an instruction enters, none for one that enters none

### Skip

```mach
pub def Skip: fun(*u8, usize, usize) usize
```

the length of the comment, string or character constant that starts at `at` in the `len` bytes of `text`, 0 where
none starts there. one never closed runs to where the dialect's reader stops reading it, never past `len`

### Widens

```mach
pub def Widens: fun(*masc.core.inst.Inst) masc.core.requirement.Ids
```

the extensions an instruction widens the selection in force by, static, the empty list for none

## Functions

### plain_width

```mach
pub fun plain_width(widths: *Widths, width: u8) opt[str]
```

the directive of `widths` that writes data of `width` bytes of the width's own kind, none when the dialect has none

### bit

```mach
pub fun bit(i: u32) u64
```

the bit of directive `i` in a mask of the narrowings in force

### insns

```mach
pub fun insns(ds: Directives) *Insns
```

the instructions the dialect states by their encoding: those of its raw directive, none for a dialect with none

### push_of

```mach
pub fun push_of(ds: Directives) opt[*Directive]
```

the directive of `ds` that saves what is in force, none for a dialect with no stack

### mode_directive

```mach
pub fun mode_directive(ds: Directives, m: *masc.core.mode.Mode, v: *masc.core.mode.Value) opt[*Directive]
```

the directive of `ds` that sets mode `m` to value `v`, none when it has none

### pop_of

```mach
pub fun pop_of(ds: Directives) opt[*Directive]
```

the directive of `ds` that restores what its push saved, none for a dialect with no stack

### restate_of

```mach
pub fun restate_of(ds: Directives) opt[*Directive]
```

the directive of `ds` that restates the selection, the first, which a listing restates it by, none for a dialect with
none

### raw_of

```mach
pub fun raw_of(ds: Directives) opt[*Directive]
```

the directive of `ds` that states an instruction by its encoding, none for a dialect with none

### raw_form

```mach
pub fun raw_form(insns: *Insns, length: u8) *Format
```

the raw form of `insns` for encodings of `length` bytes, which states one by a lone unsigned immediate of its width,
nil when it has none. a form of up to eight bytes takes its encoding so, which `registry__raw_forms_hold` holds every
registered dialect to, and a wider one as a literal

### attribute_of

```mach
pub fun attribute_of(ds: Directives) opt[*Directive]
```

the directive of `ds` that states traits by attribute tag, none for a dialect with none

### state_of

```mach
pub fun state_of(ds: Directives, axis: u32, value: u8) opt[*Directive]
```

the directive of `ds` that sets axis `axis` to value `value`, none for a dialect with none

### spell

```mach
pub fun spell(d: *Directive, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

directive `d` spelled as a statement starts, its name and its word, onto `out`

### entering

```mach
pub fun entering(source: *Source, ins: *masc.core.inst.Inst, values: masc.core.state.Settings) masc.core.state.Settings
```

the values of the axes after `ins`, of a dialect `source`, runs under `values`

### axis_directive

```mach
pub fun axis_directive(ds: Directives, axis: u32, value: u8) opt[u32]
```

the index of the directive of `ds` that sets axis `axis` to `value`, none when it has none

### closing

```mach
pub fun closing(source: *Source, text: *u8, len: usize) opt[usize]
```

the offset in the `len` bytes of `text` of the `}` that closes a braced block of `source`'s text, as an inline
block's body is closed, the block's `{` just before `text`. a brace in a comment, a string or a character constant
is the dialect's text and neither opens nor closes. none when the text ends first

