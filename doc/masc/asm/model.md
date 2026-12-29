[masc](../README.md) / [asm](README.md) / **model**

# masc.asm.model

the assembly source model: statements read into a builder through a table of directives

the assembler reads statements from a feed and writes them through one
`masc.build` builder, which owns the sections, labels, layout and
relocations. what it keeps of its own is what only the source states: the
facts the directives declare of each symbol, indexed by the builder's
label, the numbered labels by number, the section stack, and the
directives by name. a label and an instruction are read here, and every
directive is a row of a name, the syntax of its operands and a handler, in
a layer of rows: the core rows, the set's own rows, and any the caller
adds. the rows are indexed once, and a name two layers state is refused, so
adding a directive is adding a row and never an edit here.

the set's own rows are its integer data directives and one row per name
of its dialect's directives (`masc.core.source`), which reads the word that
chooses among the dialect's rows of that name and does what that row's edit
states. the selection a restatement states, the narrowings and state in
force over it, their stack and the views they make are the assembler's, and
the builder is told the view each statement after them is written
under, which the instructions are read under as well.

a name in an expression resolves through the builder's labels: `.` is the
place the operand is written, `1b` and `1f` are the nearest numbered label
before and after, and a name `.set` or `.equ` equates stands for its value.
a difference of labels is the builder's to measure. assembly stops at the
first refusal, and the refusal is the assembler's result: nothing it read
is handed on.

at the end, every name the source holds becomes a symbol: with the binding
a directive declared, local when it is defined, and another object's when
it is only referred to. a name in the private spelling of the object's format, as elf's `.L`, stays out of
the symbol table unless declared otherwise, its type and size kept for a symbol the object keeps for it.

Source: [`src/asm/model.mach`](../../../src/asm/model.mach)

Uses types from [`masc.asm.source`](source.md), [`masc.build.refusal`](../build/refusal.md), [`masc.build.state`](../build/state.md), [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.mode`](../core/mode.md), [`masc.core.operand`](../core/operand.md), [`masc.core.register`](../core/register.md), [`masc.core.relax`](../core/relax.md), [`masc.core.set`](../core/set.md), [`masc.core.state`](../core/state.md), [`masc.core.syntax`](../core/syntax.md), [`masc.core.unmet`](../core/unmet.md), [`masc.format.dialect`](../format/dialect.md), [`masc.syntax.expr`](../syntax/expr.md), [`masc.syntax.float`](../syntax/float.md).

| Type | | |
| :--- | :--- | :--- |
| [`Item`](#item) | `def` | what one operand of a directive is |
| [`Shape`](#shape) | `rec` | the syntax of a directive's operands, items separated by commas |
| [`Argument`](#argument) | `tag` | one operand read |
| [`Operand`](#operand) | `rec` | an operand and the text it was read from |
| [`Args`](#args) | `rec` | what a handler is handed |
| [`Directive`](#directive) | `rec` | a directive's row |
| [`Directives`](#directives) | `rec` | directive rows as a pointer to rows and a count |
| [`Layer`](#layer) | `rec` | a layer of directives, as the core set, call frame information or line numbers |
| [`Layers`](#layers) | `rec` | layers as a pointer to layer pointers and a count |
| [`Options`](#options) | `rec` | what the assembler is asked to make |
| [`Lacked`](#lacked) | `tag` | what of a context a refusal of assembly names it lacks, one at most |
| [`Name`](#name) | `rec` | the name of the label a refusal is about, by value, so it outlives the assembler |
| [`Refusal`](#refusal) | `rec` | why assembly stopped, which outlives the assembler and so holds nothing of it |
| [`Facts`](#facts) | `rec` | what the source declared of one label |
| [`Defining`](#defining) | `rec` | a coff symbol definition `.def` opened and `.endef` has not closed |
| [`Assembler`](#assembler) | `rec` | the assembler of one object |
| [`Keys`](#keys) | `rec` | what keeps a section apart from the others of its name, each none for a section it does not |

| Functions | |
| :--- | :--- |
| [`finished`](#finished) | the finish of a layer that writes nothing at the end |
| [`carrying`](#carrying) | the builder's refusal as the diagnostic of source text, which keeps all it says of the text: its wording, what a refused encoding needed of the selection and mink's cause |
| [`nowhere`](#nowhere) | a refusal of `message` at no place of the text |
| [`refused_build`](#refused_build) | the builder's refusal `b`, with the modes it names when it refuses a selection |
| [`naming`](#naming) | how the object's format names sections, whose conventions a section the source opens takes |
| [`init`](#init) | an assembler of an object for `options.arch` over `s`, under the object's context `object`, reading the rows of `core`, a row per integer data directive of the set handled by `integers`, a row per directive of the dialect that enters a section by its own name handled by `entering`, its index in the dialect's the row's parameter, the rows of `symbols` when it is not nil, and the caller's layers |
| [`dnit`](#dnit) | give back everything the assembler owns, the builder with it and then the views it wrote under |
| [`reading`](#reading) | `len` bytes of the assembler's own for a lexer to read a text's statements from (`source.lexer`), kept until it is released |
| [`builder`](#builder) | the builder the assembler writes through, for a layer's handlers |
| [`label_named`](#label_named) | the label named `v`, made when it is new |
| [`only_referred`](#only_referred) | whether the source refers to `l` and says nothing else of it, so it is neither placed, given a value nor declared to bind, and `finish` makes it another object's symbol unless a layer gives it a value first |
| [`here`](#here) | a new label placed at the cursor, which `.` names where an operand is written |
| [`bind`](#bind) | `e` with `.` bound to the cursor and its labels noted as referred to at `at` |
| [`refuse`](#refuse) | a refusal of `message` at operand `k` of `args`, or at the operands' start when there is no such operand |
| [`position`](#position) | the position of operand `k` of `args` |
| [`given`](#given) | whether operand `k` of `args` is given |
| [`constant`](#constant) | operand `k` of `args` as a constant |
| [`constant_or`](#constant_or) | operand `k` of `args` as a constant, `otherwise` when it is not given |
| [`datum`](#datum) | operand `k` of `args` written as a datum of `width` bytes: a constant in the set's byte order, a symbol's address, or a difference of labels, each `.` the place it is written |
| [`symbol`](#symbol) | the label operand `k` of `args` names |
| [`defined`](#defined) | the label operand `k` of `args` names, which the statement places or gives a value or storage, where a refusal about it then points |
| [`declare_binding`](#declare_binding) | label `l` declared to bind as `binding`, refused when another binding was declared |
| [`declare_search`](#declare_search) | label `l` declared a weak external searched for as `search`, its fallback what `.set` equates it to, refused when another binding or search was declared |
| [`declare_visibility`](#declare_visibility) | label `l` declared to be visible as `visibility`, refused when another visibility was declared |
| [`declare_kind`](#declare_kind) | label `l` declared to name a `kind`, refused when another type was declared |
| [`declare_size`](#declare_size) | label `l` declared to be `size` bytes |
| [`kind_declared`](#kind_declared) | the type declared of label `l`, none when no directive declared one |
| [`binding_of`](#binding_of) | the binding declared of label `l`, none when no directive declared one |
| [`equate`](#equate) | label `l` equated to `e`, its `.` bound to the cursor: `.set` when `fixed` is false, which may redefine it, and `.equ` when true, which may not, and neither may redefine a label placed |
| [`enter_past`](#enter_past) | label `l` stated an alternate entry (`build.label.enter`), refused once a value is given to it, as clang refuses it |
| [`enter`](#enter) | the section named `name`, opened as `spec` when it is new and refused when `stated` and it was opened otherwise, made current with the section before it the previous |
| [`enter_kept`](#enter_kept) | the section `enter` enters under keys `k`: the section of that name, number, comdat group and owner, and under a selection its own symbol leads or none, never one that differs in any of them, refused when its group or its own selection is of another rule |
| [`linked`](#linked) | the section a link-order section names by `name` to be ordered after: the section of the label of that name placed so far, else the first section of that name not kept apart, a symbol read before a section's name |
| [`switch_to`](#switch_to) | section `s` made current, the current one becoming the previous |
| [`push_section`](#push_section) | the current and previous sections pushed onto the section stack, refused while a bridge is half stated |
| [`pop_section`](#pop_section) | the sections the last push saved made current and previous again |
| [`swap_previous`](#swap_previous) | the previous section and the current one swapped |
| [`enter_bridges`](#enter_bridges) | the section the dialect states bridges in made current: no section of the object, so the builder is left with none and only the bridge's symbol indices and type word are read until another section is entered |
| [`bridging`](#bridging) | whether the section the dialect states bridges in is current |
| [`bridge_index`](#bridge_index) | label `l` named by a symbol index of the bridge being stated: its symbol, then its thunk |
| [`previous_of`](#previous_of) | the previous section, to restore after a directive that writes elsewhere |
| [`restore_previous`](#restore_previous) | the previous section set back to `p` |
| [`string`](#string) | a string read at the reader's position, its escapes read into the assembler's strings, which hold room for the statement's every byte so a string read earlier does not move |
| [`unquoted`](#unquoted) | the name the `len` bytes between a quoted name's quotes at `text` spell (`masc.syntax.name`), read into the assembler's strings, which grow to hold it |
| [`symbol_name`](#symbol_name) | a symbol name read at the reader's position, bare or in quotes (`masc.syntax.name`), a quoted one into the assembler's strings |
| [`read_item`](#read_item) | one operand of kind `kind` read at the reader's position, for a row that reads its operands itself |
| [`ended`](#ended) | the refusal of text left after a statement's operands, at its column |
| [`run`](#run) | every statement of `feed` read and written, to its end or the first refusal |
| [`diagnosed`](#diagnosed) | the refusal of `d`, stated at `site`, with what it needed resolved against the context `view`, and refused as `UNMET_FULL` when that is more than an unmet requirement holds |
| [`finish`](#finish) | what every layer writes at the end, every label made a symbol, and mink's neutral object built, the builder's and lent until it is taken (`build.take`) or the assembler is released |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNKNOWN_DIRECTIVE` | `str` | `"no directive has this name"` | why a directive, its operand or a symbol it states is refused |
| `DUPLICATE` | `str` | `"two rows state this directive"` |  |
| `NOT_CONSTANT` | `str` | `"the expression is not a constant"` |  |
| `SPECIFIED` | `str` | `"a specifier has no meaning here"` |  |
| `RANGE` | `str` | `"the value is out of range of its width"` |  |
| `TWO_BINDINGS` | `str` | `"the symbol is given two bindings"` |  |
| `TWO_SEARCHES` | `str` | `"the weak external is given two searches"` |  |
| `NO_FALLBACK` | `str` | `` "the weak external has a search and no symbol `.set` names as its fallback" `` |  |
| `TWO_VISIBILITIES` | `str` | `"the symbol is given two visibilities"` |  |
| `TWO_TYPES` | `str` | `"the symbol is given two types"` |  |
| `FIXED` | `str` | `"a symbol defined by .equ cannot be redefined"` |  |
| `LABELLED` | `str` | `"the symbol is already defined as a label"` |  |
| `EQUATED` | `str` | `"the label is already equated to a value"` |  |
| `NO_BEFORE` | `str` | `"the numbered label is not defined before this reference"` |  |
| `NEVER_AFTER` | `str` | `"the numbered label is never defined after this reference"` |  |
| `LOCAL_UNDEFINED` | `str` | `"the local symbol is never defined"` |  |
| `LATE_DIFFERENCE` | `str` | `"the symbol is referred to before it is equated to a difference of labels"` |  |
| `SHOWN_DIFFERENCE` | `str` | `"a symbol equated to a difference of labels is not a symbol of the object"` |  |
| `CHANGED` | `str` | `"the section is given other attributes than it was opened with"` |  |
| `EMPTY_STACK` | `str` | `"the section stack is empty"` |  |
| `NO_PREVIOUS` | `str` | `"there is no previous section"` |  |
| `NOT_A_NAME` | `str` | `"a symbol name is expected here"` |  |
| `NOT_A_STRING` | `str` | `"a string is expected here"` |  |
| `NOT_A_NUMBER` | `str` | `"a number is expected here"` |  |
| `MODE_TWICE` | `str` | `"the assembler mode is stated twice"` |  |
| `UNKNOWN_FORM` | `str` | `"the dialect states no such form"` |  |
| `NOTHING_PUSHED` | `str` | `"no narrowing is pushed to pop"` |  |
| `UNKNOWN_EXTENSION` | `str` | `"the set has no such extension"` |  |
| `NOT_AN_EDIT` | `str` | `` "an extension is expected after `+` or `-`" `` |  |
| `STILL_IMPLIED` | `str` | `"another extension the selection holds implies it"` |  |
| `CONFLICTING` | `str` | `"the selection holds two extensions that cannot be held together"` |  |
| `EXPECTED_COMMA` | `str` | `"a comma is expected here"` |  |
| `UNKNOWN_TAG` | `str` | `"the object's format encodes no axis of the architecture as this attribute tag"` |  |
| `TAG_VALUE` | `str` | `"the object's format maps this value to no setting of the attribute tag's trait"` |  |
| `OTHER_SELECTION` | `str` | `"the selection is not the object's, which owns it"` |  |
| `LENGTH_MISMATCH` | `str` | `"the encoding's low bits state another instruction length"` |  |
| `RESERVED_LENGTH` | `str` | `"the encoding's low bits state a length no raw form takes"` |  |
| `UNMET_FULL` | `str` | `"the refusal needs more extensions than it can name"` |  |
| `STATE_STATED` | `str` | `"the context states two values of one state axis, or one no axis takes"` |  |
| `EMPTY_QUANTITY` | `str` | `"the context bounds a quantity of the register file to no value"` |  |
| `NOT_BRIDGING` | `str` | `"the symbol index is outside the section the dialect states bridges in"` |  |
| `BRIDGE_ORDER` | `str` | `"the bridge is stated out of order. the order is a symbol index of its symbol, one of its thunk, then its type word"` |  |
| `BRIDGE_WIDTH` | `str` | `"the bridge type word is not four bytes"` |  |
| `BRIDGE_ROLE` | `str` | `"the bridge type word states no role"` |  |
| `BRIDGE_UNFINISHED` | `str` | `"the bridge is left without its symbol, thunk or type word"` |  |
| `BRIDGE_STATEMENT` | `str` | `"a label or instruction stands in the section the dialect states bridges in"` |  |
| `HERE` | `u32` | `syntax.HERE` | the handle `.` resolves to, which every operand binds to the place it is written before the builder sees it |
| `NAME` | `Item` | `0` |  |
| `EXPRESSION` | `Item` | `1` |  |
| `STRING` | `Item` | `2` |  |
| `REGISTER` | `Item` | `3` |  |
| `WORD` | `Item` | `4` |  |
| `FLOAT` | `Item` | `5` |  |
| `DATUM` | `Item` | `6` |  |
| `NO_LAYERS` | `Layers` | `Layers{...}` | no layers beyond the assembler's own |
| `NOT_DEFINING` | `Defining` | `Defining{...}` | no definition open |
| `NO_KEYS` | `Keys` | `Keys{...}` | keys that keep a section apart by nothing |
| `NO_ITEMS` | `Shape` | `Shape{...}` | no operands |
| `ONE` | `Shape` | `Shape{...}` | one name, as `.option push` |
| `TEXT` | `Shape` | `Shape{...}` | operands the handler reads itself |
| `NAMES` | `Shape` | `Shape{...}` | a list of names, as `.globl a, b` |
| `EXPRESSIONS` | `Shape` | `Shape{...}` | a list of expressions, as `.uleb128 1, x` |
| `DATA` | `Shape` | `Shape{...}` | a list of data of one width, as `.long 1, x`, a symbol with the kind a specifier of the set states |
| `STRINGS` | `Shape` | `Shape{...}` | a list of strings, as `.ascii "a", "b"` |
| `FLOATS` | `Shape` | `Shape{...}` | a list of floating point numbers, as `.double 1.5` |

## Types

### Item

```mach
pub def Item: u8
```

what one operand of a directive is

| Field | Type | |
| :--- | :--- | :--- |
| `NAME` |  | a symbol name |
| `EXPRESSION` |  | an expression |
| `STRING` |  | a string in quotes, its escapes read |
| `REGISTER` |  | a register of the set, by its syntax's names |
| `WORD` |  | a name after any of the set's type prefixes, as `@function` |
| `FLOAT` |  | a floating point literal (`masc.syntax.float.float_literal`) |
| `DATUM` |  | an expression written as a datum of the directive's width, whose symbol a specifier of the set's syntax may state a kind for, which the width's own kind is the default of |

### Shape

```mach
pub rec Shape {
    items:  *Item;
    len:    u32;
    least:  u32;
    repeat: bool;
    text:   bool;
}
```

the syntax of a directive's operands, items separated by commas

| Field | Type | |
| :--- | :--- | :--- |
| `items` | `*Item` | each operand's kind in order |
| `len` | `u32` | how many kinds |
| `least` | `u32` | how many operands must be present, those after them optional, and any of them empty when it is not one of these |
| `repeat` | `bool` | whether the last kind repeats, as a list of values |
| `text` | `bool` | whether the handler reads its operands itself, from the reader, and the items say nothing |

### Argument

```mach
pub tag Argument: u8 {
    absent;
    name:       View;
    expression: masc.syntax.expr.Expr;
    string:     View;
    register:   masc.core.register.Id;
    word:       View;
    float:      masc.syntax.float.Float;
}
```

one operand read

| Case | Payload | |
| :--- | :--- | :--- |
| `absent` |  | an empty operand |
| `name` | `View` | a name |
| `expression` | `masc.syntax.expr.Expr` | an expression, its `.` still HERE |
| `string` | `View` | a string's bytes |
| `register` | `masc.core.register.Id` | a register |
| `word` | `View` | a word, its prefix left out |
| `float` | `masc.syntax.float.Float` | a floating point literal, rounded once its width is known |

### Operand

```mach
pub rec Operand {
    at:    usize;
    len:   usize;
    value: Argument;
}
```

an operand and the text it was read from

### Args

```mach
pub rec Args {
    directive: *Directive;
    layer:     *Layer;
    statement: *masc.asm.source.Statement;
    reader:    *masc.core.syntax.Reader;
    items:     *Operand;
    count:     u32;
}
```

what a handler is handed

| Field | Type | |
| :--- | :--- | :--- |
| `directive` | `*Directive` | its row |
| `layer` | `*Layer` | the layer of the row |
| `statement` | `*masc.asm.source.Statement` | the statement |
| `reader` | `*masc.core.syntax.Reader` | a reader over the operands, at their end once read or at their start for a row that reads them itself |
| `items` | `*Operand` | the operands read |
| `count` | `u32` | how many |

### Directive

```mach
pub rec Directive {
    name:     str;
    operands: Shape;
    handler:  fun(*Assembler, *Args) err[masc.core.diagnostic.Diagnostic];
    param:    u64;
    kind:     masc.core.operand.FixupKind;
}
```

a directive's row

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, its dot included, read without regard to ascii case |
| `operands` | `Shape` | the syntax of its operands |
| `handler` | `fun(*Assembler, *Args) err[masc.core.diagnostic.Diagnostic]` | what it does, or the refusal of its operands at their column |
| `param` | `u64` | a number the handler reads, as a data directive's width |
| `kind` | `masc.core.operand.FixupKind` | the fixup kind a data directive's symbol is relocated by, operand.NO_FIXUP for the width's own |

### Directives

```mach
pub rec Directives {
    at:  *Directive;
    len: u32;
}
```

directive rows as a pointer to rows and a count

### Layer

```mach
pub rec Layer {
    name:       str;
    directives: Directives;
    context:    ptr;
    finish:     fun(ptr, *Assembler) err[Refusal];
}
```

a layer of directives, as the core set, call frame information or line numbers

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is |
| `directives` | `Directives` | its rows |
| `context` | `ptr` | its state, which its handlers reach through their args |
| `finish` | `fun(ptr, *Assembler) err[Refusal]` | what it writes once every statement is read, as a layer of call frame information writes its tables |

### Layers

```mach
pub rec Layers {
    at:  **Layer;
    len: u32;
}
```

layers as a pointer to layer pointers and a count

### Options

```mach
pub rec Options {
    arch:    *mink.catalog.arch.Arch;
    formats: *mink.format.registry.Registry;
    abi:     *mink.catalog.arch.Abi;
    dialect: *masc.format.dialect.Dialect;
    layers:  Layers;
    modes:   masc.core.mode.Settings;
    name:    View;
}
```

what the assembler is asked to make

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | the architecture of the object |
| `formats` | `*mink.format.registry.Registry` | the format registry the object's format facts are read from, borrowed for the assembly |
| `abi` | `*mink.catalog.arch.Abi` | the architecture's abi row, the object's conventions, as `-mabi=lp64d` names riscv64's float abi, nil for an architecture with none |
| `dialect` | `*masc.format.dialect.Dialect` | the assembly dialect of the object's format for the architecture, the format the object is built for, whose private spelling starts the names the format keeps out of its symbol table, as elf's `.L`, and whose word keeps a section apart from others of its name |
| `layers` | `Layers` | the directive layers beyond the core rows and the set's data rows |
| `modes` | `masc.core.mode.Settings` | the assembler modes the source starts at, as `--pic` states, each mode at most once and every other at its initial value |
| `name` | `View` | the object's name, no other object's in a link it is linked in, as the path of its source |

### Lacked

```mach
pub tag Lacked: u8 {
    none;
    mode:  masc.build.refusal.Mismatch;
    unmet: masc.core.unmet.Unmet;
}
```

what of a context a refusal of assembly names it lacks, one at most

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing |
| `mode` | `masc.build.refusal.Mismatch` | the architecture and what of its entry the object's context lacks, when it does not enter it |
| `unmet` | `masc.core.unmet.Unmet` | what the refused statement needed that the context in force where it was refused lacked |

### Name

```mach
pub rec Name {
    bytes: [NAME_KEPT]u8;
    kept:  usize;
    len:   usize;
}
```

the name of the label a refusal is about, by value, so it outlives the assembler

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `[NAME_KEPT]u8` | its first bytes |
| `kept` | `usize` | how many of them are its |
| `len` | `usize` | its whole length, 0 for no label or one of no name |

### Refusal

```mach
pub rec Refusal {
    message: str;
    name:    Name;
    span:    masc.core.diagnostic.Span;
    site:    masc.core.diagnostic.Position;
    lacked:  Lacked;
    cause:   opt[mink.base.fail.Fail];
}
```

why assembly stopped, which outlives the assembler and so holds nothing of it

| Field | Type | |
| :--- | :--- | :--- |
| `message` | `str` | the wording |
| `name` | `Name` | the name of the label it is about |
| `span` | `masc.core.diagnostic.Span` | the text refused |
| `site` | `masc.core.diagnostic.Position` | where the file being assembled states it, for a refusal in an expansion |
| `lacked` | `Lacked` | what of a context it names the context lacked |
| `cause` | `opt[mink.base.fail.Fail]` | mink's refusal, when the object or its format refused what the source stated, as a property note's bit no trait row maps, which it names |

### Facts

```mach
pub rec Facts {
    binding:    opt[*mink.model.symbol.Binding];
    visibility: opt[*mink.model.symbol.Visibility];
    kind:       opt[*mink.model.symbol.Kind];
    size:       masc.build.state.Size;
    search:     opt[*mink.model.symbol.Search];
    equated:    opt[masc.syntax.expr.Expr];
    fixed:      bool;
    used:       opt[masc.core.diagnostic.Position];
    named:      opt[masc.core.diagnostic.Span];
    placed:     opt[masc.core.diagnostic.Span];
}
```

what the source declared of one label

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `opt[*mink.model.symbol.Binding]` | the binding a directive declared |
| `visibility` | `opt[*mink.model.symbol.Visibility]` | the visibility a directive declared |
| `kind` | `opt[*mink.model.symbol.Kind]` | the type `.type` declared |
| `size` | `masc.build.state.Size` | the size `.size` declared |
| `search` | `opt[*mink.model.symbol.Search]` | how the link searches for it before its fallback stands in, which a directive declared of a weak external whose fallback `.set` names |
| `equated` | `opt[masc.syntax.expr.Expr]` | the value `.set` or `.equ` gave it |
| `fixed` | `bool` | whether `.equ` gave it, so nothing may redefine it |
| `used` | `opt[masc.core.diagnostic.Position]` | where a statement first referred to it by its handle |
| `named` | `opt[masc.core.diagnostic.Span]` | where a directive first named it |
| `placed` | `opt[masc.core.diagnostic.Span]` | where a statement placed it, or last gave it a value or storage |

### Defining

```mach
pub rec Defining {
    open:  bool;
    label: masc.build.state.Label;
    class: opt[u64];
    type:  opt[u64];
}
```

a coff symbol definition `.def` opened and `.endef` has not closed

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | whether one is open |
| `label` | `masc.build.state.Label` | its symbol |
| `class` | `opt[u64]` | the storage class `.scl` stated, none before it does |
| `type` | `opt[u64]` | the type `.type` stated, none before it does |

### Assembler

```mach
pub rec Assembler {
    a:        *std.allocator.Allocator;
    set:      *masc.core.set.Set;
    object:   *masc.core.state.Context;
    dialect:  *masc.format.dialect.Dialect;
    b:        masc.build.state.Builder;
    layers:   std.collections.vector.Vector[*Layer];
    rows:     std.collections.vector.Vector[Directive];
    own:      std.collections.vector.Vector[Layer];
    basis:    *Basis;
    active:   u64;
    values:   masc.core.state.Settings;
    pushed:   std.collections.vector.Vector[Saved];
    site:     masc.core.diagnostic.Position;
    bases:    std.collections.vector.Vector[*Basis];
    index:    std.collections.vector.Vector[Entry];
    facts:    std.collections.vector.Vector[Facts];
    numbered: std.collections.map.Map[u64, Numbered];
    stack:    std.collections.vector.Vector[Frame];
    apart:    std.collections.vector.Vector[Apart];
    previous: opt[masc.build.state.Section];
    bridging: Bridging;
    items:    std.collections.vector.Vector[Operand];
    strings:  std.collections.vector.Vector[u8];
    spelled:  std.collections.vector.Vector[u8];
    copies:   std.collections.vector.Vector[Copy];
    names:    masc.core.syntax.Symbols;
    stores:   masc.core.syntax.Stores;
    defining: Defining;
    heard:    masc.core.relax.Expansion;
}
```

the assembler of one object

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator |
| `set` | `*masc.core.set.Set` | the instruction set |
| `object` | `*masc.core.state.Context` | the object's context, the caller's selection at the state its architecture starts it at |
| `dialect` | `*masc.format.dialect.Dialect` | the assembly dialect of the object's format |
| `b` | `masc.build.state.Builder` | the builder everything is written through |
| `layers` | `std.collections.vector.Vector[*Layer]` | every layer, the core first |
| `rows` | `std.collections.vector.Vector[Directive]` | the set's own rows, made from its widths and its dialect's directives |
| `own` | `std.collections.vector.Vector[Layer]` | the layer of those rows |
| `basis` | `*Basis` | the selection the narrowings in force narrow |
| `active` | `u64` | the narrowings in force, one bit per row of the dialect's directives |
| `values` | `masc.core.state.Settings` | the state in force, the object's until a state directive sets an axis |
| `pushed` | `std.collections.vector.Vector[Saved]` | the statement states saved by the dialect's push, the last on top |
| `site` | `masc.core.diagnostic.Position` | where the file being assembled states the statement being read, the start before the first |
| `bases` | `std.collections.vector.Vector[*Basis]` | every selection a statement state has narrowed, the object's first, each with its views, which outlive the builder |
| `index` | `std.collections.vector.Vector[Entry]` | every row by name, in ascending order of folded name |
| `facts` | `std.collections.vector.Vector[Facts]` | per label, label id less one, what the source declared of it |
| `numbered` | `std.collections.map.Map[u64, Numbered]` | the numbered labels by number |
| `stack` | `std.collections.vector.Vector[Frame]` | the section stack |
| `apart` | `std.collections.vector.Vector[Apart]` | the sections opened apart from others of their name, by the number they were opened with |
| `previous` | `opt[masc.build.state.Section]` | the section `.previous` returns to |
| `bridging` | `Bridging` | the bridge being stated in the section the dialect states bridges in, and whether that section is current |
| `items` | `std.collections.vector.Vector[Operand]` | the operands of the directive being read |
| `strings` | `std.collections.vector.Vector[u8]` | the bytes of its strings |
| `spelled` | `std.collections.vector.Vector[u8]` | a name copied to be handed to the builder |
| `copies` | `std.collections.vector.Vector[Copy]` | the copy of each text read that its statements are read from, kept so a view of one outlives its reading |
| `names` | `masc.core.syntax.Symbols` | the symbols the syntax resolves names through |
| `stores` | `masc.core.syntax.Stores` | what a statement is read into, its operand values, literal bytes and the requirements a refused instruction names, grown to what the largest statement takes |
| `defining` | `Defining` | the coff symbol definition open, NOT_DEFINING where none is |
| `heard` | `masc.core.relax.Expansion` | the instructions of the statement being read, reused from one to the next |

### Keys

```mach
pub rec Keys {
    unique: opt[u64];
    group:  opt[View];
    rule:   *mink.model.group.Rule;
    owner:  opt[masc.build.state.Section];
    lone:   *mink.model.group.Rule;
}
```

what keeps a section apart from the others of its name, each none for a section it does not

| Field | Type | |
| :--- | :--- | :--- |
| `unique` | `opt[u64]` | the number it is opened apart with, as elf's `unique, 1` |
| `group` | `opt[View]` | the signature of the comdat group it is in |
| `rule` | `*mink.model.group.Rule` | the rule that group keeps a copy by, read with `group`, or with `owner` the associative rule of a section kept with its owner, as a coff associative selection keeps it |
| `owner` | `opt[masc.build.state.Section]` | the section it is ordered after, as an elf link-order section, or kept with under the associative rule |
| `lone` | `*mink.model.group.Rule` | the rule of the comdat selection its own symbol leads, in no group and of no owner, nil for a section under none |

## Functions

### finished

```mach
pub fun finished(context: ptr, a: *Assembler) err[Refusal]
```

the finish of a layer that writes nothing at the end

### carrying

```mach
pub fun carrying(at: masc.core.diagnostic.Diagnostic, why: masc.build.refusal.Refusal) masc.core.diagnostic.Diagnostic
```

the builder's refusal as the diagnostic of source text, which keeps all it says of the text: its wording, what a
refused encoding needed of the selection and mink's cause

| Parameter | |
| :--- | :--- |
| `at` | a diagnostic marking the text refused, its wording and cause replaced |
| `why` | the builder's refusal |
| **returns** | the diagnostic |

### nowhere

```mach
pub fun nowhere(message: str) Refusal
```

a refusal of `message` at no place of the text

### refused_build

```mach
pub fun refused_build(b: masc.build.refusal.Refusal) Refusal
```

the builder's refusal `b`, with the modes it names when it refuses a selection

### naming

```mach
pub fun naming(m: *Assembler) *mink.format.contract.Naming
```

how the object's format names sections, whose conventions a section the source opens takes

### init

```mach
pub fun init(a: *std.allocator.Allocator, s: *masc.core.set.Set, object: *masc.core.state.Context, options: Options, core: *Layer, symbols: *Layer, integers: fun(*Assembler, *Args) err[masc.core.diagnostic.Diagnostic], entering: fun(*Assembler, *Args) err[masc.core.diagnostic.Diagnostic]) res[Assembler, Refusal]
```

an assembler of an object for `options.arch` over `s`, under the object's context `object`, reading the rows of
`core`, a row per integer data directive of the set handled by `integers`, a row per directive of the dialect that
enters a section by its own name handled by `entering`, its index in the dialect's the row's parameter, the rows of
`symbols` when it is not nil, and the caller's layers

### dnit

```mach
pub fun dnit(m: *Assembler)
```

give back everything the assembler owns, the builder with it and then the views it wrote under

### reading

```mach
pub fun reading(m: *Assembler, len: usize) res[*u8, masc.build.refusal.Refusal]
```

`len` bytes of the assembler's own for a lexer to read a text's statements from (`source.lexer`), kept until it is
released

| Parameter | |
| :--- | :--- |
| `m` | the assembler |
| `len` | the text's length |
| **returns** | the bytes, nil for a length of 0, or the refusal when memory ran out |

### builder

```mach
pub fun builder(m: *Assembler) *masc.build.state.Builder
```

the builder the assembler writes through, for a layer's handlers

### label_named

```mach
pub fun label_named(m: *Assembler, v: View) res[masc.build.state.Label, masc.build.refusal.Refusal]
```

the label named `v`, made when it is new

### only_referred

```mach
pub fun only_referred(m: *Assembler, l: masc.build.state.Label) bool
```

whether the source refers to `l` and says nothing else of it, so it is neither placed, given a value nor declared to
bind, and `finish` makes it another object's symbol unless a layer gives it a value first

### here

```mach
pub fun here(m: *Assembler) res[masc.build.state.Label, masc.build.refusal.Refusal]
```

a new label placed at the cursor, which `.` names where an operand is written

### bind

```mach
pub fun bind(m: *Assembler, e: *masc.syntax.expr.Expr, at: masc.core.diagnostic.Position) err[masc.build.refusal.Refusal]
```

`e` with `.` bound to the cursor and its labels noted as referred to at `at`

### refuse

```mach
pub fun refuse(args: *Args, k: u32, message: str) masc.core.diagnostic.Diagnostic
```

a refusal of `message` at operand `k` of `args`, or at the operands' start when there is no such operand

### position

```mach
pub fun position(args: *Args, k: u32) masc.core.diagnostic.Position
```

the position of operand `k` of `args`

### given

```mach
pub fun given(args: *Args, k: u32) bool
```

whether operand `k` of `args` is given

### constant

```mach
pub fun constant(args: *Args, k: u32) res[i64, masc.core.diagnostic.Diagnostic]
```

operand `k` of `args` as a constant

### constant_or

```mach
pub fun constant_or(args: *Args, k: u32, otherwise: i64) res[i64, masc.core.diagnostic.Diagnostic]
```

operand `k` of `args` as a constant, `otherwise` when it is not given

### datum

```mach
pub fun datum(m: *Assembler, args: *Args, k: u32, width: u64) err[masc.core.diagnostic.Diagnostic]
```

operand `k` of `args` written as a datum of `width` bytes: a constant in the set's byte order, a symbol's address,
or a difference of labels, each `.` the place it is written

### symbol

```mach
pub fun symbol(m: *Assembler, args: *Args, k: u32) res[masc.build.state.Label, masc.core.diagnostic.Diagnostic]
```

the label operand `k` of `args` names

### defined

```mach
pub fun defined(m: *Assembler, args: *Args, k: u32) res[masc.build.state.Label, masc.core.diagnostic.Diagnostic]
```

the label operand `k` of `args` names, which the statement places or gives a value or storage, where a refusal about
it then points

### declare_binding

```mach
pub fun declare_binding(m: *Assembler, l: masc.build.state.Label, binding: *mink.model.symbol.Binding) err[masc.build.refusal.Refusal]
```

label `l` declared to bind as `binding`, refused when another binding was declared

### declare_search

```mach
pub fun declare_search(m: *Assembler, l: masc.build.state.Label, search: *mink.model.symbol.Search) err[masc.build.refusal.Refusal]
```

label `l` declared a weak external searched for as `search`, its fallback what `.set` equates it to, refused when
another binding or search was declared

### declare_visibility

```mach
pub fun declare_visibility(m: *Assembler, l: masc.build.state.Label, visibility: *mink.model.symbol.Visibility) err[masc.build.refusal.Refusal]
```

label `l` declared to be visible as `visibility`, refused when another visibility was declared

### declare_kind

```mach
pub fun declare_kind(m: *Assembler, l: masc.build.state.Label, kind: *mink.model.symbol.Kind) err[masc.build.refusal.Refusal]
```

label `l` declared to name a `kind`, refused when another type was declared

### declare_size

```mach
pub fun declare_size(m: *Assembler, l: masc.build.state.Label, size: masc.build.state.Size) err[masc.build.refusal.Refusal]
```

label `l` declared to be `size` bytes

### kind_declared

```mach
pub fun kind_declared(m: *Assembler, l: masc.build.state.Label) opt[*mink.model.symbol.Kind]
```

the type declared of label `l`, none when no directive declared one

### binding_of

```mach
pub fun binding_of(m: *Assembler, l: masc.build.state.Label) opt[*mink.model.symbol.Binding]
```

the binding declared of label `l`, none when no directive declared one

### equate

```mach
pub fun equate(m: *Assembler, l: masc.build.state.Label, e: masc.syntax.expr.Expr, fixed: bool, at: masc.core.diagnostic.Position) err[masc.build.refusal.Refusal]
```

label `l` equated to `e`, its `.` bound to the cursor: `.set` when `fixed` is false, which may redefine it, and `.equ`
when true, which may not, and neither may redefine a label placed

### enter_past

```mach
pub fun enter_past(m: *Assembler, l: masc.build.state.Label) err[masc.build.refusal.Refusal]
```

label `l` stated an alternate entry (`build.label.enter`), refused once a value is given to it, as clang refuses it

### enter

```mach
pub fun enter(m: *Assembler, name: View, spec: masc.build.state.Spec, stated: bool, unique: opt[u64]) err[masc.build.refusal.Refusal]
```

the section named `name`, opened as `spec` when it is new and refused when `stated` and it was opened otherwise, made
current with the section before it the previous. with `unique` it is the section of that name opened apart with that
number, never the one the name alone enters

### enter_kept

```mach
pub fun enter_kept(m: *Assembler, name: View, spec: masc.build.state.Spec, stated: bool, k: Keys) err[masc.build.refusal.Refusal]
```

the section `enter` enters under keys `k`: the section of that name, number, comdat group and owner, and under a
selection its own symbol leads or none, never one that differs in any of them, refused when its group or its own
selection is of another rule. a section any key keeps apart is never
the one the name alone enters

### linked

```mach
pub fun linked(m: *Assembler, name: View) opt[masc.build.state.Section]
```

the section a link-order section names by `name` to be ordered after: the section of the label of that name placed so
far, else the first section of that name not kept apart, a symbol read before a section's name. none when neither
is, as no symbol placed later is read

### switch_to

```mach
pub fun switch_to(m: *Assembler, s: masc.build.state.Section) err[masc.build.refusal.Refusal]
```

section `s` made current, the current one becoming the previous

### push_section

```mach
pub fun push_section(m: *Assembler) err[masc.build.refusal.Refusal]
```

the current and previous sections pushed onto the section stack, refused while a bridge is half stated

### pop_section

```mach
pub fun pop_section(m: *Assembler) err[masc.build.refusal.Refusal]
```

the sections the last push saved made current and previous again

### swap_previous

```mach
pub fun swap_previous(m: *Assembler) err[masc.build.refusal.Refusal]
```

the previous section and the current one swapped

### enter_bridges

```mach
pub fun enter_bridges(m: *Assembler) err[masc.build.refusal.Refusal]
```

the section the dialect states bridges in made current: no section of the object, so the builder is left with none
and only the bridge's symbol indices and type word are read until another section is entered. the section current
before it becomes the previous

### bridging

```mach
pub fun bridging(m: *Assembler) bool
```

whether the section the dialect states bridges in is current

### bridge_index

```mach
pub fun bridge_index(m: *Assembler, l: masc.build.state.Label, at: masc.core.diagnostic.Position) err[masc.build.refusal.Refusal]
```

label `l` named by a symbol index of the bridge being stated: its symbol, then its thunk

### previous_of

```mach
pub fun previous_of(m: *Assembler) opt[masc.build.state.Section]
```

the previous section, to restore after a directive that writes elsewhere

### restore_previous

```mach
pub fun restore_previous(m: *Assembler, p: opt[masc.build.state.Section])
```

the previous section set back to `p`

### string

```mach
pub fun string(m: *Assembler, rd: *masc.core.syntax.Reader) res[View, masc.core.diagnostic.Diagnostic]
```

a string read at the reader's position, its escapes read into the assembler's strings, which hold room for the
statement's every byte so a string read earlier does not move

### unquoted

```mach
pub fun unquoted(m: *Assembler, text: *u8, len: usize) res[View, masc.build.refusal.Refusal]
```

the name the `len` bytes between a quoted name's quotes at `text` spell (`masc.syntax.name`), read into the
assembler's strings, which grow to hold it. ESCAPE for an escape the name may not hold

### symbol_name

```mach
pub fun symbol_name(m: *Assembler, rd: *masc.core.syntax.Reader) res[View, masc.core.diagnostic.Diagnostic]
```

a symbol name read at the reader's position, bare or in quotes (`masc.syntax.name`), a quoted one into the
assembler's strings

### read_item

```mach
pub fun read_item(m: *Assembler, rd: *masc.core.syntax.Reader, kind: Item) res[Argument, masc.core.diagnostic.Diagnostic]
```

one operand of kind `kind` read at the reader's position, for a row that reads its operands itself

### ended

```mach
pub fun ended(rd: *masc.core.syntax.Reader) err[masc.core.diagnostic.Diagnostic]
```

the refusal of text left after a statement's operands, at its column

### run

```mach
pub fun run(m: *Assembler, feed: *masc.asm.source.Feed) err[Refusal]
```

every statement of `feed` read and written, to its end or the first refusal

### diagnosed

```mach
pub fun diagnosed(d: masc.core.diagnostic.Diagnostic, site: masc.core.diagnostic.Position, view: *masc.core.state.Context) Refusal
```

the refusal of `d`, stated at `site`, with what it needed resolved against the context `view`, and refused as
`UNMET_FULL` when that is more than an unmet requirement holds

### finish

```mach
pub fun finish(m: *Assembler) res[*mink.model.object.Object, Refusal]
```

what every layer writes at the end, every label made a symbol, and mink's neutral object built, the builder's and lent
until it is taken (`build.take`) or the assembler is released. a builder refusal about a label names it and is placed
where the source states it, or first refers to it for one about a reference, and one about a view at the statement that first put it in force

