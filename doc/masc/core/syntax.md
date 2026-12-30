[masc](../README.md) / [core](README.md) / **syntax**

# masc.core.syntax

the syntax rows every instruction set fills in

a syntax spells each row of a set by one template: its mnemonic, its
operands in their written order and the text between them. the printer
and the parser in `masc.syntax` both read the template, the register
file's names and aliases, and each enumeration's members, so no spelling
is written twice. an alias is a further template over a base row, with
where each base operand's value comes from, the values its operands exclude
beyond those the operands they read as do, the condition under which it
applies and its preference for printing. a sequence spelling is a template
over several rows, as risc-v's `call`, each step's operands taken from its
operands or fixed, so the printer writes such instructions as one statement
and the parser reads it back to them. specifiers spell the fixup kinds
a symbol takes, and hooks spell what differs per set: immediates, memory,
register lists, ids and literals. a set carries one syntax.

a template is text with holes. `<n>` is operand n, and `<n:format>` hands
`format` to the operand's hook. a register has no hook, and its one format,
`<n:number>`, spells the register by its number within its operand's one
class rather than by its name, as aarch64's `za1v.s[w13, 3]` spells the tile
za1.s by its 1 beside the slice's direction. a template may write an operand
again, as sve's destructive `add z0.s, p0/m, z0.s, z1.s` writes `<Zdn>`
twice: it prints at each hole, and the parser refuses a later spelling that
reads another value. a later hole may instead spell a value derived from
the operand's, its format a derivation: `<n:+k>` a register k numbers past
or an immediate k more, and `<n:=c>` the register of the same number in
class c, or in the first of `c,d,...` that holds it. it prints the derived value as a hole of no format would, and the
parser reads it so and refuses another value. `<[` and `]>` enclose an
optional group, printed when every operand in it is present and read when
the text holds it, so a group of optional operands is absent exactly when
they are none, and a group with no operand, as aarch64's `<[#]>`, is printed
and optional to read. a space prints as one space and reads any run of white
space, white space is also read before text that follows a hole, and every
other character is itself.

a template's mnemonic is its text before the first space, hole or group,
its leading words that are the syntax's prefixes joined to it, each by the
one space after it, as x86's `lock add` and `rep movsb`, whose rows are
rows of their own. a syntax indexes its rows and aliases by mnemonic, the
keys sorted and each entry naming its candidates in the order the parser
tries them, so the parser reaches a mnemonic's candidates by search rather
than by scan, a joined one by its whole key. the text joins a prefix to the
word after it by any run of white space.

Source: [`src/core/syntax.mach`](../../../src/core/syntax.mach)

Uses types from [`masc.core.diagnostic`](diagnostic.md), [`masc.core.dispatch`](dispatch.md), [`masc.core.field`](field.md), [`masc.core.form`](form.md), [`masc.core.inst`](inst.md), [`masc.core.mode`](mode.md), [`masc.core.operand`](operand.md), [`masc.core.register`](register.md), [`masc.core.relax`](relax.md), [`masc.core.requirement`](requirement.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `def` | what a piece of a template is |
| [`Piece`](#piece) | `rec` | one piece of a template |
| [`Derivation`](#derivation) | `tag` | how a hole spells a value derived from its operand's rather than the value itself, by its format's first character |
| [`Forms`](#forms) | `rec` | a set's spelling of each of its rows, one template per row of its codec |
| [`Flip`](#flip) | `rec` | an enumerant, condition or immediate operand of an alias with bits flipped, as an inverted condition |
| [`Bits`](#bits) | `rec` | bits of an operand of an alias that a base operand holds whole, as sys's op1, CRm and op2 of the operation dc names |
| [`Mask`](#mask) | `rec` | an immediate operand of an alias that the base row's value holds with some bits fixed, as risc-v's `prefetch.i` over the offset of `ori` |
| [`Source`](#source) | `tag` | where an alias takes one of its base row's operand values from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count, one per operand of the base row |
| [`Excluded`](#excluded) | `tag` | the values an alias operand excludes, in the shape of the exclusions of the operand it reads as |
| [`Exclusion`](#exclusion) | `rec` | values an operand of an alias never takes though the operand it reads as admits them, as risc-v's `ssrdp`, whose rd is never x0 |
| [`Exclusions`](#exclusions) | `rec` | exclusions as a pointer to static exclusions and a count, in ascending order of operand, each operand at most once |
| [`Derive`](#derive) | `rec` | the operands of an alias that are not its base's, and the values it computes rather than states, as aarch64's `lsl` over `ubfm` |
| [`Alias`](#alias) | `rec` | a further spelling of a base row, as risc-v's `mv` of `addi` or aarch64's `cmp` of `subs` |
| [`Aliases`](#aliases) | `rec` | aliases as a pointer to static aliases and a count, in base row order |
| [`Specifier`](#specifier) | `rec` | the spelling of a fixup kind on a symbol, as `%pcrel_hi(<0>)`, `:lo12:<0>` or `<0>@PLT` |
| [`Formats`](#formats) | `rec` | object formats as a pointer to static rows and a count, none for every format |
| [`Specifiers`](#specifiers) | `rec` | specifiers as a pointer to static specifiers and a count |
| [`Relocation`](#relocation) | `rec` | a sequence operand's symbol given a fixup kind, as the target of risc-v's `call` takes the call pair's |
| [`Part`](#part) | `tag` | where a step of a sequence spelling takes one operand value from |
| [`Parts`](#parts) | `rec` | parts as a pointer to static parts and a count, one per operand of the step's row |
| [`Step`](#step) | `rec` | one instruction of a sequence spelling |
| [`Steps`](#steps) | `rec` | steps as a pointer to static steps and a count |
| [`Sequence`](#sequence) | `rec` | a spelling of several instructions as one statement, as risc-v's `call <0>` of an auipc and a jalr that one relocation covers |
| [`Sequences`](#sequences) | `rec` | a syntax's sequence spellings |
| [`Expand`](#expand) | `def` | the instructions a macro's values become, into `out`, or false when they are no instruction's, as a symbol where the macro builds a constant |
| [`Macro`](#macro) | `rec` | a spelling of several instructions as one statement whose instructions its values decide, as risc-v's `li` of a constant, which is one instruction to eight by the constant |
| [`Macros`](#macros) | `rec` | a syntax's macros |
| [`Resolved`](#resolved) | `tag` | what a name in an operand resolves to |
| [`Equated`](#equated) | `rec` | what a name equated to an expression of symbols stands for |
| [`Spelling`](#spelling) | `tag` | how a name in an operand is spelled, which decides what it may stand for |
| [`Symbols`](#symbols) | `rec` | the caller's symbols, which the parser names and the printer spells |
| [`Reader`](#reader) | `rec` | the state the parser hands a hook, positioned at the operand it reads |
| [`Named`](#named) | `rec` | the operands a caller names in the text it hands the parser, as an inline block's `{x}`, which stand for a value the caller states rather than one the text spells |
| [`Short`](#short) | `rec` | the most pool slots, literal bytes and alternatives the reads of a reader found too few, 0 for a store that held every read |
| [`Stores`](#stores) | `rec` | what a reader reads a statement into, grown to what the statement takes and kept across statements |
| [`Writer`](#writer) | `rec` | the state the printer hands a hook |
| [`Hook`](#hook) | `rec` | how one kind of operand is spelled |
| [`RegisterHook`](#registerhook) | `rec` | how a register no row's name spells is read and written, by its class and number in its identity, as aarch64's S3_\<op1>_C\<n>_C\<m>_\<op2> system registers |
| [`Hooks`](#hooks) | `rec` | the hooks of a syntax, each nil when no row of the set has such an operand |
| [`Candidate`](#candidate) | `rec` | a row's own spelling or an alias, as the parser tries it |
| [`Entry`](#entry) | `rec` | the candidates that share one mnemonic |
| [`Index`](#index) | `rec` | a syntax's rows and aliases by mnemonic |
| [`Prefixes`](#prefixes) | `rec` | the words a syntax joins to the word after them into one mnemonic, as x86's `lock`, `rep` and `{nf}`, which select rows of their own rather than an encoding of one row, as a pointer to static words and a count |
| [`Syntax`](#syntax) | `rec` | the assembly syntax of a set |
| [`Statement`](#statement) | `def` | what a syntax reads around a statement's instructions, from the reader's position, before the rows read them: spir-v's `%r =` binding of the result id the row's `effect.Values` defines, and wat's folded forms and module fields, which nest instructions in the order the stream does not hold them |
| [`Lead`](#lead) | `def` | what a syntax writes before an instruction, as spir-v's `%r = ` of the result id the row's `effect.Values` defines, which its template then does not write, or the refusal of a value it cannot spell |

| Functions | |
| :--- | :--- |
| [`derivation`](#derivation-1) | the derivation `format` states |
| [`derive`](#derive-1) | the value derivation `d` gives from `value` of `desc` over `file`, none where it gives none: a register past the last any of the operand's classes holds, a class that holds no register of the number, or a value of another kind |
| [`class_name`](#class_name) | the class name of a `=c,d,...` derivation's list `names` that starts at `at`, up to the next comma |
| [`piece`](#piece-1) | the piece of `template` at `at` |
| [`dialectal`](#dialectal) | whether specifier `s` belongs to some formats' dialects alone |
| [`reads`](#reads) | whether specifier `s` is read and written under the dialect of format `f`, nil for text of no known format, which reads only the specifiers of every format |
| [`own_spelling`](#own_spelling) | whether the dialect of format `f` spells fixup kind `kind`, on an operand that takes it by default, by a specifier of its own, as mach-o's `@PAGE` spells adrp's page, so a bare symbol there is no spelling of that dialect |
| [`stores`](#stores-1) | empty stores, which allocate from `a` as a read grows them |
| [`dnit`](#dnit) | the storage of `s` given back |
| [`over`](#over) | reader `r` set to read into `s` from empty, nothing yet found short |
| [`regrown`](#regrown) | whether a read through `r` into `s` found a store short, each such store grown to what the read found it short of by `field.regrow`, so a read is retried only while it states a need its stores do not hold |
| [`takes_specifier`](#takes_specifier) | whether a symbol on an operand of default fixup kind `kind` is read only under a specifier in the dialect of format `f`: the syntax's own rule, or a specifier of that dialect's own spelling the kind (`own_spelling`) |
| [`lower`](#lower) | `c` in lower case when it is an ascii capital |
| [`is_blank`](#is_blank) | whether `c` is white space between the words of a mnemonic's text |
| [`prefixed`](#prefixed) | whether the `len` bytes of `text` from `at` spell one of `prefixes`, byte for byte as templates spell them |
| [`mnemonic`](#mnemonic) | the mnemonic of `template`: its text before the first space, hole or group, each leading word of `prefixes` joined to the word after it by the space between them |
| [`compare`](#compare) | how mnemonic `a` orders against `b`, bytes in order and without regard to ascii case when the syntax folds, a run of white space in either read as the one space between a prefix and its word |
| [`template`](#template) | the template of candidate `c` of `syntax` |
| [`hook`](#hook-1) | the hook of `syntax` that spells `shape`, nil for a shape spelled from its table or a group spelled as its members |
| [`fixed_value`](#fixed_value) | the value row `r` fixes its operand `j` to, the register its effect fixes or the one address the operand admits, none for an operand it leaves free |
| [`alias_operand`](#alias_operand) | the operand an alias reads as its operand `k`, nil when neither its derivation nor a source gives one |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `END` | `Kind` | `0` |  |
| `TEXT` | `Kind` | `1` |  |
| `SPACE` | `Kind` | `2` |  |
| `HOLE` | `Kind` | `3` |  |
| `OPEN` | `Kind` | `4` |  |
| `CLOSE` | `Kind` | `5` |  |
| `BROKEN` | `Kind` | `6` |  |
| `NUMBER` | `str` | `"number"` | the format of a register hole that spells the register by its number within its operand's one class |
| `MAX_PAST` | `u32` | `0xFFFF` | the most a `+k` derivation steps |
| `NO_FORMS` | `Forms` | `Forms{...}` | the forms of a syntax of a set with no rows |
| `NO_EXCLUSIONS` | `Exclusions` | `Exclusions{...}` | the exclusions of an alias that excludes nothing beyond its operands |
| `NO_ALIASES` | `Aliases` | `Aliases{...}` | the aliases of a syntax with none |
| `NO_SPECIFIERS` | `Specifiers` | `Specifiers{...}` | the specifiers of a syntax with none |
| `HERE` | `u32` | `0xFFFF_FFFF` | the handle of the place a statement is written at, which its reader's caller binds to a label there, as `.` |
| `OWN` | `u32` | `0xFFFF_FFFE` | the handle of the label at a sequence's first instruction that a part of it names, which the reader's caller binds to a label there spelled by the syntax's own stem, as risc-v's `.Lpcrel_hi0` |
| `MAX_ANONYMOUS` | `usize` | `32` | the longest spelling a syntax reserves for anonymous labels |
| `NO_SEQUENCES` | `Sequences` | `Sequences{...}` | the sequence spellings of a syntax with none |
| `NO_MACROS` | `Macros` | `Macros{...}` | the macros of a syntax with none |
| `ADDRESS_BASE` | `u8` | `1` | the base register of an address a name stands for, which a run of its holes has read |
| `ADDRESS_OFFSET` | `u8` | `2` | the displacement of an address a name stands for, which a run of its holes has read |
| `NO_ENTRIES` | `Index` | `Index{...}` | the index of a syntax with no rows or aliases |
| `NO_PREFIXES` | `Prefixes` | `Prefixes{...}` | the prefixes of a syntax whose mnemonics are one word |

## Types

### Kind

```mach
pub def Kind: u8
```

what a piece of a template is

| Field | Type | |
| :--- | :--- | :--- |
| `END` |  | the end of the template |
| `TEXT` |  | a character that is itself |
| `SPACE` |  | a space |
| `HOLE` |  | an operand |
| `OPEN` |  | the start of an optional group |
| `CLOSE` |  | the end of an optional group |
| `BROKEN` |  | a `<` that opens nothing well formed |

### Piece

```mach
pub rec Piece {
    kind:    Kind;
    at:      usize;
    len:     usize;
    operand: u8;
    format:  View;
}
```

one piece of a template

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `at` | `usize` | its offset in the template |
| `len` | `usize` | its length in the template |
| `operand` | `u8` | a hole's operand |
| `format` | `View` | a hole's format, empty when it has none |

### Derivation

```mach
pub tag Derivation: u8 {
    none;
    past:  u32;
    class: View;
    broken;
}
```

how a hole spells a value derived from its operand's rather than the value itself, by its format's first character

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the value itself, a format that starts with neither `+` nor `=` |
| `past` | `u32` | `+k`, the value k on: a tuple's member k, as aarch64 casp's pair `<Xs>, <X(s+1)>` whose x30 pairs with xzr and sysp's `xzr, xzr` whose zero pair is xzr twice, a register k numbers past in the first of the operand's classes that holds that number, or an immediate k more, as sme's slice range `za.d[w8, 0:1]` |
| `class` | `View` | `=c` or `=c,d,...`, the register of the same number in the first of the named classes that holds it, as aarch64 sqincb's `<Xdn>, <Wdn>` written `<n:=w,wzr>`, whose xzr spells wzr |
| `broken` |  | a format starting as a derivation that is none well formed: no k from 1 to MAX_PAST, or an empty class name |

### Forms

```mach
pub rec Forms {
    at:  *str;
    len: u32;
}
```

a set's spelling of each of its rows, one template per row of its codec

### Flip

```mach
pub rec Flip {
    operand: u8;
    mask:    u32;
}
```

an enumerant, condition or immediate operand of an alias with bits flipped, as an inverted condition

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the alias's operand |
| `mask` | `u32` | the bits flipped |

### Bits

```mach
pub rec Bits {
    operand: u8;
    lo:      u8;
    len:     u8;
}
```

bits of an operand of an alias that a base operand holds whole, as sys's op1, CRm and op2 of the operation dc names

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the alias's operand, an immediate or an enumerant |
| `lo` | `u8` | the lowest bit of its value the base operand holds |
| `len` | `u8` | how many bits it holds |

### Mask

```mach
pub rec Mask {
    operand: u8;
    mask:    u64;
    value:   u64;
}
```

an immediate operand of an alias that the base row's value holds with some bits fixed, as risc-v's `prefetch.i` over the offset of `ori`

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the alias's operand, the base value with the mask's bits cleared |
| `mask` | `u64` | the bits the alias fixes |
| `value` | `u64` | what the base value holds in those bits |

### Source

```mach
pub tag Source: u8 {
    operand:  u8;
    flipped:  Flip;
    masked:   Mask;
    bits:     Bits;
    register: u32;
    value:    masc.core.operand.Value;
    derived;
    fixed;
}
```

where an alias takes one of its base row's operand values from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the value of this operand of the alias |
| `flipped` | `Flip` | an operand of the alias with bits flipped |
| `masked` | `Mask` | an operand of the alias with the bits of a mask fixed to a value |
| `bits` | `Bits` | bits of an operand of the alias, an immediate value of them |
| `register` | `u32` | the register at this row of the file, as the x0 of risc-v's `j` |
| `value` | `masc.core.operand.Value` | this value, which holds no register |
| `derived` |  | what the alias's derivation computes |
| `fixed` |  | the value the base row fixes the operand to, the register its effect fixes or the one address its operand admits, as the al and es:[rdi] of x86's `stosb` |

### Sources

```mach
pub rec Sources {
    at:  *Source;
    len: u32;
}
```

sources as a pointer to static sources and a count, one per operand of the base row

### Excluded

```mach
pub tag Excluded: u8 {
    register:  masc.core.operand.Numbers;
    immediate: masc.core.operand.Integers;
    relative:  masc.core.operand.Integers;
    enumerant: masc.core.operand.Numbers;
    condition: masc.core.operand.Numbers;
}
```

the values an alias operand excludes, in the shape of the exclusions of the operand it reads as

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.operand.Numbers` | register numbers within a class, whichever class holds them, as operand.Register's |
| `immediate` | `masc.core.operand.Integers` | values compared as the operand's value, as operand.Immediate's |
| `relative` | `masc.core.operand.Integers` | offsets compared as the target's value, as operand.Relative's offset |
| `enumerant` | `masc.core.operand.Numbers` | values the enumeration admits, each compared whole whether or not the enumeration is a mask |
| `condition` | `masc.core.operand.Numbers` | values the condition's enumeration admits, compared as an enumerant's |

### Exclusion

```mach
pub rec Exclusion {
    operand:  u8;
    excluded: Excluded;
}
```

values an operand of an alias never takes though the operand it reads as admits them, as risc-v's `ssrdp`, whose rd is never x0

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the alias's operand |
| `excluded` | `Excluded` | the values it excludes beyond those its operand excludes |

### Exclusions

```mach
pub rec Exclusions {
    at:  *Exclusion;
    len: u32;
}
```

exclusions as a pointer to static exclusions and a count, in ascending order of operand, each operand at most once

### Derive

```mach
pub rec Derive {
    operands: masc.core.row.Operands;
    base:     fun(*masc.core.operand.Value, *masc.core.operand.Value) bool;
    alias:    fun(*masc.core.operand.Value, *masc.core.operand.Value) bool;
}
```

the operands of an alias that are not its base's, and the values it computes rather than states, as aarch64's `lsl`
over `ubfm`

| Field | Type | |
| :--- | :--- | :--- |
| `operands` | `masc.core.row.Operands` | the alias's operands, which its sources do not then give |
| `base` | `fun(*masc.core.operand.Value, *masc.core.operand.Value) bool` | fills each derived base value from the alias's values, false when they have no base form. nil when no source is derived, as dc's operation whose bits sys's op1, CRm and op2 hold |
| `alias` | `fun(*masc.core.operand.Value, *masc.core.operand.Value) bool` | fills each alias value no source gives from the base's values, false when the alias does not apply. nil when the sources give every value |

### Alias

```mach
pub rec Alias {
    row:        u32;
    template:   str;
    count:      u8;
    sources:    Sources;
    derive:     *Derive;
    exclusions: Exclusions;
    requires:   masc.core.requirement.Requirement;
    preference: u8;
    refused:    str;
}
```

a further spelling of a base row, as risc-v's `mv` of `addi` or aarch64's `cmp` of `subs`

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the base row, by its index in the codec's rows |
| `template` | `str` | its spelling over its own operands |
| `count` | `u8` | how many operands it has |
| `sources` | `Sources` | where each base operand's value comes from, one per base operand |
| `derive` | `*Derive` | its own operands and what it computes, nil when its operands are its base's and its sources state everything |
| `exclusions` | `Exclusions` | the values its operands never take though the operands they read as admit them |
| `requires` | `masc.core.requirement.Requirement` | the alternatives of extensions a selection must hold, any one fully, besides its base row's, as risc-v's `frflags` needs F |
| `preference` | `u8` | 0 when it is only read, or its rank among the aliases of its base that apply, the highest printed |
| `refused` | `str` | why the reader refuses text of it that its base row admits, naming the spellings to write in its place, as a bare `pushf` in x86-64 code, whose size it does not say. nil when it reads, and such an alias is of preference 0  an alias is admitted when the selection holds both its base row's requirement and its own, the empty one adding nothing, and the reader and the printer both ask. an alias applies to a base value when every source agrees with it, its derivation, if any, accepts it, every value its base's bits assemble is one its operand admits, and none of its values is one it excludes. the reader refuses an excluded value as it refuses any other, and the printer writes such a value by another spelling. the operands of an alias without a derivation are the base operands its sources take them from, and a derived alias's own operands admit the values the reader takes for them |

### Aliases

```mach
pub rec Aliases {
    at:  *Alias;
    len: u32;
}
```

aliases as a pointer to static aliases and a count, in base row order

### Specifier

```mach
pub rec Specifier {
    template: str;
    operand:  masc.core.operand.FixupKind;
    fixup:    masc.core.operand.FixupKind;
    fold:     fun(i64) i64;
    formats:  Formats;
}
```

the spelling of a fixup kind on a symbol, as `%pcrel_hi(<0>)`, `:lo12:<0>` or `<0>@PLT`

| Field | Type | |
| :--- | :--- | :--- |
| `template` | `str` | its spelling around one hole, the expression it applies to. a template that starts with its hole binds the symbol before it, so an addend follows it, and any other template wraps the whole expression |
| `operand` | `masc.core.operand.FixupKind` | the fixup kind an operand takes by default that it applies to, NO_FIXUP for an operand of none, as a marker |
| `fixup` | `masc.core.operand.FixupKind` | the fixup kind it gives the symbol there |
| `fold` | `fun(i64) i64` | its value over a constant, nil when it refuses one |
| `formats` | `Formats` | the object formats whose dialects alone read and write it, as mach-o's `<0>@PAGE`, none for every format's. a writer under one of them prefers it to a spelling of every format |

### Formats

```mach
pub rec Formats {
    at:  **mink.catalog.format.Format;
    len: u32;
}
```

object formats as a pointer to static rows and a count, none for every format

### Specifiers

```mach
pub rec Specifiers {
    at:  *Specifier;
    len: u32;
}
```

specifiers as a pointer to static specifiers and a count

### Relocation

```mach
pub rec Relocation {
    operand: u8;
    fixup:   masc.core.operand.FixupKind;
}
```

a sequence operand's symbol given a fixup kind, as the target of risc-v's `call` takes the call pair's

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the sequence's operand, a symbol of no specifier |
| `fixup` | `masc.core.operand.FixupKind` | the fixup kind the step's symbol takes |

### Part

```mach
pub tag Part: u8 {
    operand:  u8;
    symbol:   Relocation;
    register: masc.core.register.Id;
    value:    masc.core.operand.Value;
    here:     masc.core.operand.FixupKind;
}
```

where a step of a sequence spelling takes one operand value from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the value of this operand of the sequence |
| `symbol` | `Relocation` | a symbol operand of the sequence, given a fixup kind |
| `register` | `masc.core.register.Id` | this register, by its identity |
| `value` | `masc.core.operand.Value` | this value, which holds no register |
| `here` | `masc.core.operand.FixupKind` | the label at the sequence's first instruction, given this fixup kind, as the label risc-v's `%pcrel_lo` names in the low part of `lla`, which a parser names by OWN |

### Parts

```mach
pub rec Parts {
    at:  *Part;
    len: u32;
}
```

parts as a pointer to static parts and a count, one per operand of the step's row

### Step

```mach
pub rec Step {
    row:   *masc.core.row.Row;
    parts: Parts;
}
```

one instruction of a sequence spelling

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row it writes |
| `parts` | `Parts` | where each of its operands takes its value from |

### Steps

```mach
pub rec Steps {
    at:  *Step;
    len: u32;
}
```

steps as a pointer to static steps and a count

### Sequence

```mach
pub rec Sequence {
    template: str;
    operands: masc.core.row.Operands;
    steps:    Steps;
    when:     masc.core.mode.Settings;
    requires: masc.core.requirement.Requirement;
}
```

a spelling of several instructions as one statement, as risc-v's `call <0>` of an auipc and a jalr that one
relocation covers. the printer writes such a sequence by it, and the parser reads it back to the same instructions

| Field | Type | |
| :--- | :--- | :--- |
| `template` | `str` | its spelling over its own operands |
| `operands` | `masc.core.row.Operands` | what each of its operands admits, as a row's do |
| `steps` | `Steps` | the instructions it is, in order |
| `when` | `masc.core.mode.Settings` | the assembler modes it holds under, as risc-v's `la` is a got load only under pic, mode.NO_SETTINGS for every one |
| `requires` | `masc.core.requirement.Requirement` | what the selection must hold for it, as the got load of `la` is an ld only at rv64 and an lw only at rv32, requirement.NO_ALTERNATIVES for every selection |

### Sequences

```mach
pub rec Sequences {
    at:    *Sequence;
    len:   u32;
    named: *u32;
}
```

a syntax's sequence spellings

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Sequence` | the spellings in ascending order of their first step's row, and in the printer's preference among those |
| `len` | `u32` | how many there are |
| `named` | `*u32` | the index of each spelling in ascending order of mnemonic under the syntax's case rule, so the parser searches them |

### Expand

```mach
pub def Expand: fun(*Reader, *masc.core.operand.Value, *masc.core.relax.Expansion) bool
```

the instructions a macro's values become, into `out`, or false when they are no instruction's, as a symbol where the
macro builds a constant

| Field | Type | |
| :--- | :--- | :--- |
| `reader` |  | the reader the macro was read by, whose context and syntax the instructions are found under |
| `values` |  | the values of the macro's operands |

### Macro

```mach
pub rec Macro {
    template: str;
    operands: masc.core.row.Operands;
    requires: masc.core.requirement.Requirement;
    expand:   Expand;
}
```

a spelling of several instructions as one statement whose instructions its values decide, as risc-v's `li` of a
constant, which is one instruction to eight by the constant. a sequence spelling's steps are the same for every
value, so a macro states its expansion as a function instead. the parser reads it as it reads a sequence, and tries
the syntax's own spelling when it expands to nothing

| Field | Type | |
| :--- | :--- | :--- |
| `template` | `str` | its spelling over its own operands |
| `operands` | `masc.core.row.Operands` | what each of its operands admits, as a row's do |
| `requires` | `masc.core.requirement.Requirement` | what the selection must hold for it, requirement.NO_ALTERNATIVES for every selection |
| `expand` | `Expand` | its instructions |

### Macros

```mach
pub rec Macros {
    at:  *Macro;
    len: u32;
}
```

a syntax's macros

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Macro` | the macros, in no order |
| `len` | `u32` | how many there are |

### Resolved

```mach
pub tag Resolved: u8 {
    constant: i64;
    symbol:   u32;
    equated:  Equated;
}
```

what a name in an operand resolves to

| Case | Payload | |
| :--- | :--- | :--- |
| `constant` | `i64` | an absolute value, as a name `.equ` defines |
| `symbol` | `u32` | the caller's handle for a symbol, never operand.NO_SYMBOL |
| `equated` | `Equated` | a symbol plus an addend, or the difference of two, as a name `.set` equates to `a + 4` or `a - b` |

### Equated

```mach
pub rec Equated {
    plus:   u32;
    minus:  u32;
    addend: i64;
}
```

what a name equated to an expression of symbols stands for

| Field | Type | |
| :--- | :--- | :--- |
| `plus` | `u32` | the symbol added, never operand.NO_SYMBOL |
| `minus` | `u32` | the symbol subtracted, operand.NO_SYMBOL for none |
| `addend` | `i64` | the constant added |

### Spelling

```mach
pub tag Spelling: u8 {
    bare;
    quoted;
}
```

how a name in an operand is spelled, which decides what it may stand for

| Case | Payload | |
| :--- | :--- | :--- |
| `bare` |  | written as a name token, so `.` stands for the place and decimal digits then `b` or `f` for a numbered label's reference, as the caller's symbols read them |
| `quoted` |  | written in double quotes (`masc.syntax.name`), so it stands for the symbol of exactly its bytes, whatever they are |

### Symbols

```mach
pub rec Symbols {
    context: ptr;
    resolve: fun(ptr, View, Spelling) res[Resolved, str];
    name:    fun(ptr, u32) View;
}
```

the caller's symbols, which the parser names and the printer spells

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `ptr` | the caller's state, handed to both functions |
| `resolve` | `fun(ptr, View, Spelling) res[Resolved, str]` | what a name, of the spelling it is written in, is, or the message it is refused with |
| `name` | `fun(ptr, u32) View` | the spelling of a symbol handle |

### Reader

```mach
pub rec Reader {
    text:      *u8;
    start:     usize;
    at:        usize;
    end:       usize;
    origin:    masc.core.diagnostic.Position;
    codec:     *masc.core.dispatch.Codec;
    ctx:       *masc.core.state.Context;
    syntax:    *Syntax;
    modes:     *masc.core.mode.State;
    symbols:   *Symbols;
    context:   ptr;
    row:       *masc.core.row.Row;
    pool:      *masc.core.operand.Value;
    cap:       u32;
    used:      u32;
    bytes:     *u8;
    room:      u32;
    taken:     u32;
    refused:   masc.core.field.Admissions;
    form:      masc.core.form.Form;
    lead:      usize;
    marked:    usize;
    skipped:   usize;
    bound:     masc.core.operand.Value;
    values:    *masc.core.operand.Value;
    unsized:   bool;
    short:     Short;
    sequence:  bool;
    format:    *mink.catalog.format.Format;
    specified: bool;
    named:     *Named;
    spans:     *usize;
    within:    usize;
    parts:     u8;
    reserved:  bool;
    depth:     u32;
}
```

the state the parser hands a hook, positioned at the operand it reads

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `*u8` | the source text |
| `start` | `usize` | the offset of the instruction's first byte |
| `at` | `usize` | the offset of the next byte to read |
| `end` | `usize` | the offset just past the instruction's text |
| `origin` | `masc.core.diagnostic.Position` | the position of the instruction's first byte in its source |
| `codec` | `*masc.core.dispatch.Codec` | the set's codec |
| `ctx` | `*masc.core.state.Context` | the context the statement is read under, whose view of the register file names resolve through |
| `syntax` | `*Syntax` | the syntax read |
| `modes` | `*masc.core.mode.State` | the assembler modes the statement is read under |
| `symbols` | `*Symbols` | the caller's symbols |
| `context` | `ptr` | the state the syntax's hooks keep across instructions, the caller's |
| `row` | `*masc.core.row.Row` | the base row whose spelling is read |
| `pool` | `*masc.core.operand.Value` | storage for list and variadic members, after the operand values |
| `cap` | `u32` | how many pool slots there are |
| `used` | `u32` | how many pool slots are taken |
| `bytes` | `*u8` | storage for literal bytes that cannot be borrowed from the text |
| `room` | `u32` | how many bytes there are |
| `taken` | `u32` | how many bytes are taken |
| `refused` | `masc.core.field.Admissions` | the alternatives of every candidate refused for admission, so a refusal names them all |
| `form` | `masc.core.form.Form` | the encoding form the instruction's markers state, which the parser sets as it reads them |
| `lead` | `usize` | the offset the instruction's text starts at past the markers before its mnemonic |
| `marked` | `usize` | the offset of the marker after its mnemonic, `end` for none |
| `skipped` | `usize` | the length of the marker after its mnemonic |
| `bound` | `masc.core.operand.Value` | the result the statement binds, which the syntax's statement hook reads, as spir-v's `%r =` binds the id the row's `effect.Values` defines. none when it binds none, as every machine set's statements |
| `values` | `*masc.core.operand.Value` | the values of the row's operands its own template has read so far, by operand index, none for one not yet read, as a typed literal's hook reads the id its width names. nil while an alias or anything but a row's own template is read |
| `unsized` | `bool` | whether a hook read an operand that leaves its size to the row, as x86's `[rax]` written with no size, so the parser takes the row only where no candidate of another size reads the text too, so `add [rax], 1` is refused and `add eax, [rax]` reads |
| `short` | `Short` | what a read found the pool, the literal bytes and the refused alternatives too few for, which a caller grows them to and reads again |
| `sequence` | `bool` | whether the operands read are a sequence spelling's, as risc-v's `lla <0>, <1>`. such an operand holds a whole value that the sequence's steps split and specify themselves, so no row field holds part of it |
| `format` | `*mink.catalog.format.Format` | the object format whose dialect the text is, which admits its specifiers, nil for none known |
| `specified` | `bool` | whether the expression read last named a specifier, which a hook whose operand takes its kind by a specifier alone reads, as aarch64's `:lo12:` or mach-o's `@PAGEOFF` |
| `named` | `*Named` | the operands the caller names in the text, as an inline block's `{x}`, which the parser reads before the syntax reads an operand, nil for text that names none |
| `spans` | `*usize` | where the reader leaves the offset each value of the statement it took was read at, by step and operand (`step * row.MAX_OPERANDS + operand`, `relax.MAX_STEPS` steps), the statement's start for a value the text does not hold, as a row's fixed register or a sequence's own label. nil when the caller asks none |
| `within` | `usize` | the offset of a name of `named` that stands for an address the template spells across several holes, as risc-v's `<2>(<1>)` or aarch64's `[<1>, <[#]><2>]` for `{m}`, which reads each later hole of the run and the punctuation between them as written, to the comma, space or other text outside its brackets. 0 when the reader is in no such run |
| `parts` | `u8` | the parts of the address of `within` its holes have read so far, of ADDRESS_BASE and ADDRESS_OFFSET, so a name reads each part once and a run that spells another, as an index register, is no address of a name |
| `reserved` | `bool` | whether a bare register name in an expression is refused rather than read as a symbol, which a syntax sets while it reads an operand, as x86's, whose registers carry no prefix |
| `depth` | `u32` | how many unary operators and parentheses the expression being read is nested in |

### Named

```mach
pub rec Named {
    context: ptr;
    read:    fun(ptr, *Reader, *masc.core.operand.Operand, *masc.core.operand.Value) opt[err[masc.core.diagnostic.Diagnostic]];
    address: fun(ptr, *Reader, usize) bool;
}
```

the operands a caller names in the text it hands the parser, as an inline block's `{x}`, which stand for a value the
caller states rather than one the text spells

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `ptr` | the caller's state, handed back to `read` |
| `read` | `fun(ptr, *Reader, *masc.core.operand.Operand, *masc.core.operand.Value) opt[err[masc.core.diagnostic.Diagnostic]]` | the value the name at the reader's position stands for as operand `desc`, into the value given, the reader moved past the name; the refusal of the name as that operand; or none, the reader left where it was, when no name of the caller's is there, so the syntax reads the text as its own, as aarch64's `{v0.16b}` list |
| `address` | `fun(ptr, *Reader, usize) bool` | whether the name at the offset given stands for memory, so a template that spells an address across several holes inside its brackets, as aarch64's `[<1>, <[#]><2>]`, reads that name for each of them |

### Short

```mach
pub rec Short {
    pool:         u32;
    bytes:        u32;
    alternatives: u32;
}
```

the most pool slots, literal bytes and alternatives the reads of a reader found too few, 0 for a store that held every
read. a read retried with that many may find more, as a later list is read

| Field | Type | |
| :--- | :--- | :--- |
| `pool` | `u32` | pool slots, its operand values and its members |
| `bytes` | `u32` | literal bytes |
| `alternatives` | `u32` | the alternatives of the candidates refused for admission |

### Stores

```mach
pub rec Stores {
    pool:    std.collections.vector.Vector[masc.core.operand.Value];
    bytes:   std.collections.vector.Vector[u8];
    refused: std.collections.vector.Vector[masc.core.requirement.Alternative];
}
```

what a reader reads a statement into, grown to what the statement takes and kept across statements

| Field | Type | |
| :--- | :--- | :--- |
| `pool` | `std.collections.vector.Vector[masc.core.operand.Value]` | the operand values and their members |
| `bytes` | `std.collections.vector.Vector[u8]` | the literal bytes |
| `refused` | `std.collections.vector.Vector[masc.core.requirement.Alternative]` | the alternatives of the candidates refused for admission |

### Writer

```mach
pub rec Writer {
    out:      *std.collections.vector.Vector[u8];
    codec:    *masc.core.dispatch.Codec;
    ctx:      *masc.core.state.Context;
    syntax:   *Syntax;
    modes:    *masc.core.mode.State;
    symbols:  *Symbols;
    context:  ptr;
    row:      *masc.core.row.Row;
    dot:      bool;
    values:   *masc.core.operand.Value;
    format:   *mink.catalog.format.Format;
    sequence: bool;
    reserved: bool;
}
```

the state the printer hands a hook

| Field | Type | |
| :--- | :--- | :--- |
| `out` | `*std.collections.vector.Vector[u8]` | the text appended to |
| `codec` | `*masc.core.dispatch.Codec` | the set's codec |
| `ctx` | `*masc.core.state.Context` | the context the instruction is written under, which admits an alias, nil for one that admits none |
| `syntax` | `*Syntax` | the syntax written |
| `modes` | `*masc.core.mode.State` | the assembler modes it is written for, which a sequence spelling must hold under to be written |
| `symbols` | `*Symbols` | the caller's symbols |
| `context` | `ptr` | the state the syntax's hooks keep across instructions, the caller's |
| `row` | `*masc.core.row.Row` | the base row whose value is printed |
| `dot` | `bool` | whether a relative target is written as its distance from the instruction's own address, as `.+8`, which reads back as that distance where a bare number would read as an address. a target measured from the instruction's end has no such spelling, since the writer knows no length |
| `values` | `*masc.core.operand.Value` | the values of the instruction its row's own template writes, by operand index, as a typed literal's hook reads the id its width names. nil while an alias or a sequence is written |
| `format` | `*mink.catalog.format.Format` | the object format whose dialect the text is, which admits its specifiers, nil for none known |
| `sequence` | `bool` | whether the operands written are a sequence spelling's, whose steps specify the symbols themselves |
| `reserved` | `bool` | whether a name that would read as a register must be quoted in an expression, as in x86 operands |

### Hook

```mach
pub rec Hook {
    parse: fun(*Reader, *masc.core.operand.Operand, View, *masc.core.operand.Value) err[masc.core.diagnostic.Diagnostic];
    print: fun(*Writer, *masc.core.operand.Operand, View, *masc.core.operand.Value) err[masc.core.field.Refusal];
}
```

how one kind of operand is spelled

| Field | Type | |
| :--- | :--- | :--- |
| `parse` | `fun(*Reader, *masc.core.operand.Operand, View, *masc.core.operand.Value) err[masc.core.diagnostic.Diagnostic]` | reads one value of the operand at the reader's position, its format given, or refuses the text |
| `print` | `fun(*Writer, *masc.core.operand.Operand, View, *masc.core.operand.Value) err[masc.core.field.Refusal]` | writes one value of the operand, its format given, or refuses a value it cannot spell |

### RegisterHook

```mach
pub rec RegisterHook {
    read:  fun(*Reader) opt[masc.core.register.Id];
    write: fun(*Writer, masc.core.register.Id, u8) err[masc.core.field.Refusal];
}
```

how a register no row's name spells is read and written, by its class and number in its identity, as aarch64's
S3_\<op1>_C\<n>_C\<m>_\<op2> system registers. the name table comes first: the hook reads only what no name spells and
writes only what no row names

| Field | Type | |
| :--- | :--- | :--- |
| `read` | `fun(*Reader) opt[masc.core.register.Id]` | the register the text at the reader's position spells, the reader advanced past it, or none with the reader left where it was. the hook admits what it reads under the reader's context, as the table's view does a row |
| `write` | `fun(*Writer, masc.core.register.Id, u8) err[masc.core.field.Refusal]` | the register onto the writer, or the refusal of operand `op` when it cannot spell it |

### Hooks

```mach
pub rec Hooks {
    immediate: *Hook;
    memory:    *Hook;
    list:      *Hook;
    id:        *Hook;
    literal:   *Hook;
    register:  *RegisterHook;
    group:     *Hook;
    variadic:  *Hook;
}
```

the hooks of a syntax, each nil when no row of the set has such an operand.
enumerants and conditions are spelled from their one table and take no hook, and registers from theirs first

| Field | Type | |
| :--- | :--- | :--- |
| `immediate` | `*Hook` | immediates and relative targets |
| `memory` | `*Hook` | memory operands |
| `list` | `*Hook` | register lists |
| `id` | `*Hook` | ids |
| `literal` | `*Hook` | byte literals |
| `register` | `*RegisterHook` | registers no row's name spells, nil for a set whose names spell every register |
| `group` | `*Hook` | groups read and written whole, as wat's blocktype `(type 1) (result i32)` of members the text may leave out and a try_table catch clause `(catch $e 0)`, which puts its members' values in the reader's pool as a group value. nil for a syntax that spells a group as its members in order, joined by its variadic text |
| `variadic` | `*Hook` | variadic operands whose hole states a format, read and written whole, as wat's select `(result i32 i64) (result)`, whose clauses each hold any count of its members, which puts the members' values in the reader's pool as one list value. nil for a syntax that spells every variadic operand as its members joined by its variadic text |

### Candidate

```mach
pub rec Candidate {
    row:   u32;
    alias: u32;
}
```

a row's own spelling or an alias, as the parser tries it

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row, by its index in the codec's rows, of a row's own spelling, and for an alias the row it is tried with, its base row's unless the alias is tried after every row of a mnemonic, as a respelling of an unscaled load is after the scaled rows, then the last of them |
| `alias` | `u32` | 0 for the row's own spelling, or 1 and the alias's index in the syntax's aliases, whose row is its base  candidates are tried in ascending order of row and then alias, the order of the encoder's preference |

### Entry

```mach
pub rec Entry {
    key:   str;
    first: u32;
    len:   u32;
}
```

the candidates that share one mnemonic

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the mnemonic |
| `first` | `u32` | the offset of its first candidate in the index's candidates |
| `len` | `u32` | how many candidates it has, at least one |

### Index

```mach
pub rec Index {
    at:         *Entry;
    len:        u32;
    candidates: *Candidate;
    count:      u32;
}
```

a syntax's rows and aliases by mnemonic

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Entry` | the entries as a pointer to static entries, strictly ascending by key under the syntax's case rule |
| `len` | `u32` | how many entries there are |
| `candidates` | `*Candidate` | every candidate as a pointer to static candidates, entry after entry, each row and alias once |
| `count` | `u32` | how many candidates there are |

### Prefixes

```mach
pub rec Prefixes {
    at:  *str;
    len: u32;
}
```

the words a syntax joins to the word after them into one mnemonic, as x86's `lock`, `rep` and `{nf}`, which select
rows of their own rather than an encoding of one row, as a pointer to static words and a count. each is spelled as
its templates spell it and holds no white space

### Syntax

```mach
pub rec Syntax {
    forms:      Forms;
    aliases:    Aliases;
    index:      Index;
    specifiers: Specifiers;
    sequences:  Sequences;
    macros:     Macros;
    hooks:      Hooks;
    aliased:    bool;
    join:       str;
    variadic:   str;
    fold:       bool;
    anonymous:  str;
    own:        str;
    statement:  Statement;
    lead:       Lead;
    prefixes:   Prefixes;
    number:     str;
    specified:  fun(masc.core.operand.FixupKind) bool;
}
```

the assembly syntax of a set

| Field | Type | |
| :--- | :--- | :--- |
| `forms` | `Forms` | one template per row of the codec |
| `aliases` | `Aliases` | its alias rows |
| `index` | `Index` | its rows and aliases by mnemonic |
| `specifiers` | `Specifiers` | its specifiers |
| `sequences` | `Sequences` | its spellings of several instructions as one statement |
| `macros` | `Macros` | its spellings of several instructions that their values decide, NO_MACROS for none |
| `hooks` | `Hooks` | its operand hooks |
| `aliased` | `bool` | whether a register is written by its first alias, as risc-v's abi names, rather than by its row's name |
| `join` | `str` | the text between the members of a mask |
| `variadic` | `str` | the text between the values of a variadic operand, between a group's members, and before each param of an enumerant. a text of white space alone reads as any run of white space, as a line break between wat's br_table labels |
| `fold` | `bool` | whether mnemonics, registers, enumerants and specifiers read without regard to ascii case |
| `anonymous` | `str` | the spelling it reserves for a label with no name, its handle following, which no named label may start with, at most MAX_ANONYMOUS bytes |
| `own` | `str` | the stem of the label at a sequence's first instruction that a part of it names, its number in the object following, as risc-v's `.Lpcrel_hi`, at most MAX_ANONYMOUS bytes. nil for a syntax whose sequences name none |
| `statement` | `Statement` | how a statement is read where the syntax states more around its instructions than their rows, nil for a syntax whose statements are its rows alone, as every machine set's |
| `lead` | `Lead` | what is written before an instruction's markers and mnemonic, as spir-v's `%r = `, nil for a syntax that writes nothing there, as every machine set's |
| `prefixes` | `Prefixes` | the words it joins to the word after them into one mnemonic, NO_PREFIXES for none |
| `number` | `str` | the text before an enumerant's value written by number, as aarch64's `#` in `dsb #12`, nil for a syntax whose enumerations admit no numbers |
| `specified` | `fun(masc.core.operand.FixupKind) bool` | whether a symbol on an operand that takes this fixup kind by default is read only under a specifier, as risc-v's `%lo` and aarch64's `:lo12:`, nil for a syntax whose every such symbol reads bare |

### Statement

```mach
pub def Statement: fun(*Reader) err[masc.core.diagnostic.Diagnostic]
```

what a syntax reads around a statement's instructions, from the reader's position, before the rows read them: spir-v's
`%r =` binding of the result id the row's `effect.Values` defines, and wat's folded forms and module fields, which
nest instructions in the order the stream does not hold them. it leaves the reader at what the rows read, with the
result it binds in `bound`, or refuses the text. a row's own spelling takes the bound result as its `defines` operand
when its template does not write that operand, and every other candidate refuses a bound result

### Lead

```mach
pub def Lead: fun(*Writer, *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

what a syntax writes before an instruction, as spir-v's `%r = ` of the result id the row's `effect.Values` defines,
which its template then does not write, or the refusal of a value it cannot spell

## Functions

### derivation

```mach
pub fun derivation(format: View) Derivation
```

the derivation `format` states

### derive

```mach
pub fun derive(file: *masc.core.register.File, desc: *masc.core.operand.Operand, d: Derivation, value: *masc.core.operand.Value) opt[masc.core.operand.Value]
```

the value derivation `d` gives from `value` of `desc` over `file`, none where it gives none: a register past the
last any of the operand's classes holds, a class that holds no register of the number, or a value of another kind

### class_name

```mach
pub fun class_name(names: View, at: usize) View
```

the class name of a `=c,d,...` derivation's list `names` that starts at `at`, up to the next comma

### piece

```mach
pub fun piece(template: str, at: usize) Piece
```

the piece of `template` at `at`

### dialectal

```mach
pub fun dialectal(s: *Specifier) bool
```

whether specifier `s` belongs to some formats' dialects alone

### reads

```mach
pub fun reads(s: *Specifier, f: *mink.catalog.format.Format) bool
```

whether specifier `s` is read and written under the dialect of format `f`, nil for text of no known format, which
reads only the specifiers of every format

### own_spelling

```mach
pub fun own_spelling(syntax: *Syntax, f: *mink.catalog.format.Format, kind: masc.core.operand.FixupKind) bool
```

whether the dialect of format `f` spells fixup kind `kind`, on an operand that takes it by default, by a specifier of
its own, as mach-o's `@PAGE` spells adrp's page, so a bare symbol there is no spelling of that dialect

### stores

```mach
pub fun stores(a: *std.allocator.Allocator) Stores
```

empty stores, which allocate from `a` as a read grows them

### dnit

```mach
pub fun dnit(s: *Stores)
```

the storage of `s` given back

### over

```mach
pub fun over(r: *Reader, s: *Stores)
```

reader `r` set to read into `s` from empty, nothing yet found short

### regrown

```mach
pub fun regrown(r: *Reader, s: *Stores) res[bool, std.allocator.Error]
```

whether a read through `r` into `s` found a store short, each such store grown to what the read found it short of
by `field.regrow`, so a read is retried only while it states a need its stores do not hold

| Parameter | |
| :--- | :--- |
| **returns** | whether to read again, set over the grown stores by `over`, or the allocator's error when a store failed to grow |

### takes_specifier

```mach
pub fun takes_specifier(syntax: *Syntax, f: *mink.catalog.format.Format, kind: masc.core.operand.FixupKind) bool
```

whether a symbol on an operand of default fixup kind `kind` is read only under a specifier in the dialect of format
`f`: the syntax's own rule, or a specifier of that dialect's own spelling the kind (`own_spelling`)

### lower

```mach
pub fun lower(c: u8) u8
```

`c` in lower case when it is an ascii capital

### is_blank

```mach
pub fun is_blank(c: u8) bool
```

whether `c` is white space between the words of a mnemonic's text

### prefixed

```mach
pub fun prefixed(prefixes: Prefixes, text: *u8, at: usize, len: usize) bool
```

whether the `len` bytes of `text` from `at` spell one of `prefixes`, byte for byte as templates spell them

### mnemonic

```mach
pub fun mnemonic(prefixes: Prefixes, template: str) View
```

the mnemonic of `template`: its text before the first space, hole or group, each leading word of `prefixes` joined
to the word after it by the space between them. empty when it starts with a space, hole or group

### compare

```mach
pub fun compare(syntax: *Syntax, a: View, b: View) i64
```

how mnemonic `a` orders against `b`, bytes in order and without regard to ascii case when the syntax folds, a run of
white space in either read as the one space between a prefix and its word

### template

```mach
pub fun template(syntax: *Syntax, c: Candidate) str
```

the template of candidate `c` of `syntax`

### hook

```mach
pub fun hook(syntax: *Syntax, shape: *masc.core.operand.Shape) *Hook
```

the hook of `syntax` that spells `shape`, nil for a shape spelled from its table or a group spelled as its members

### fixed_value

```mach
pub fun fixed_value(codec: *masc.core.dispatch.Codec, r: *masc.core.row.Row, j: u32) masc.core.operand.Value
```

the value row `r` fixes its operand `j` to, the register its effect fixes or the one address the operand admits, none
for an operand it leaves free

### alias_operand

```mach
pub fun alias_operand(a: *Alias, base: *masc.core.row.Row, k: u8) *masc.core.operand.Operand
```

the operand an alias reads as its operand `k`, nil when neither its derivation nor a source gives one

