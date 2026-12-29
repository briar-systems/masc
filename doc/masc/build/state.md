[masc](../README.md) / [build](README.md) / **state**

# masc.build.state

the builder's state: its sections, fragments, labels and records, and the reads every part of it shares

Source: [`src/build/state.mach`](../../../src/build/state.mach)

Uses types from [`masc.build.stats`](stats.md), [`masc.core.field`](../core/field.md), [`masc.core.fixup`](../core/fixup.md), [`masc.core.form`](../core/form.md), [`masc.core.inst`](../core/inst.md), [`masc.core.mode`](../core/mode.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.row`](../core/row.md), [`masc.core.set`](../core/set.md), [`masc.core.source`](../core/source.md), [`masc.core.state`](../core/state.md), [`masc.core.stating`](../core/stating.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Section`](#section) | `def` | a section of the builder, by its index, which is also its index in the finished object |
| [`Label`](#label) | `def` | a label, its id the symbol handle a symbolic operand carries, never operand.NO_SYMBOL |
| [`Spec`](#spec) | `rec` | what a new section is |
| [`Exposure`](#exposure) | `rec` | what makes a label a symbol of the object |
| [`Description`](#description) | `rec` | what a label that is no symbol of its own states of itself, which the symbol it becomes carries when the object keeps one for it |
| [`Difference`](#difference) | `rec` | the difference of two labels plus an addend, measured once laid out |
| [`Size`](#size) | `tag` | a symbol's size |
| [`Align`](#align) | `rec` | an alignment |
| [`Reference`](#reference) | `rec` | a symbol's address or distance as data |
| [`Formatted`](#formatted) | `rec` | an instruction stated by a format of the source dialect's instruction directive (`core_source.Insns`), as risc-v's `.insn r 0x33, 0, 0, a0, a1, a2` |
| [`Realigned`](#realigned) | `rec` | an alignment the linker realigns, as the layout placed it |
| [`Realignments`](#realignments) | `rec` | the alignments the linker realigns |
| [`Coded`](#coded) | `tag` | what an instruction fragment is written as |
| [`Code`](#code) | `rec` | an instruction fragment |
| [`Span`](#span) | `rec` | bytes of the builder's data store |
| [`Datum`](#datum) | `rec` | a datum fragment |
| [`Gap`](#gap) | `rec` | a difference fragment, a value the layout settles |
| [`Body`](#body) | `tag` | what a fragment is |
| [`Fragment`](#fragment) | `rec` | a fragment and where the current pass places it |
| [`Area`](#area) | `rec` | a section's state |
| [`Equate`](#equate) | `rec` | another label plus an addend, which a label stands for |
| [`Fallback`](#fallback) | `rec` | the label that defines a weak external when nothing else does, and how the link looks for a definition before it stands in, as a coff weak external's record names its target and its search characteristic |
| [`Bridged`](#bridged) | `rec` | the thunk that bridges a symbol between the two conventions of an image holding code of two, as an arm64ec object pairs a function with its entry thunk, each label a symbol of the object in its own right |
| [`Value`](#value) | `tag` | a label's value when it is not placed |
| [`Mark`](#mark) | `rec` | a label's state |
| [`Release`](#release) | `rec` | the system an object is built for and the versions it states (`build.release`) |
| [`Copied`](#copied) | `rec` | a copy of a merged definition the object holds (mink.model.merged) |
| [`Aim`](#aim) | `tag` | what a relocation names |
| [`Waiting`](#waiting) | `rec` | a place waiting for the next instruction or data of a section |
| [`Snapshot`](#snapshot) | `rec` | the lengths a refused finish truncates back to |
| [`Moved`](#moved) | `rec` | a label as it was before `finish` moved its definition, kept to put back when the finish is refused |
| [`Writer`](#writer) | `rec` | something that states records on the object, at the final places of what facts were attached to, as the line records are |
| [`Direct`](#direct) | `rec` | a relocation stated by itself, as `.reloc offset, name, target` states one, which the object keeps as stated, its place encoded as the statements around it encode it: the builder folds it into no field and it changes no layout |
| [`Pending`](#pending) | `rec` | a relocation found by the last encode, before the object exists |
| [`Builder`](#builder) | `rec` | the builder of one object |
| [`Raised`](#raised) | `rec` | a section the format holds the traits in, its name and the bytes the source wrote in it |
| [`Said`](#said) | `rec` | a trait the source states, its text, for a text axis, in the builder's texts |
| [`Told`](#told) | `rec` | a fact an instruction states of the object (`stating`), its data's bytes in the builder's texts |
| [`Spelling`](#spelling) | `rec` | how the source spelled a trait it stated by the format's attribute tag, its bytes in the builder's texts |
| [`Spelled`](#spelled) | `rec` | a trait the source stated by the object format's attribute tag, as it spelled it |
| [`Ct`](#ct) | `rec` | a range of statements of one section marked as built to run in constant time |
| [`Region`](#region) | `rec` | a range of statements of one section that hold data among its code |
| [`Hint`](#hint) | `rec` | a few instructions a link may shorten together |
| [`Pointed`](#pointed) | `rec` | a frame's pointer at label `label`, the routine's or table's address, or with `indirect` a slot of the object that holds it |
| [`Framed`](#framed) | `rec` | the frame of one function, stated by `cfi_start`, its rules and `cfi_end` |
| [`Cfa`](#cfa) | `rec` | the canonical frame address an open frame's rules leave, as a register plus an offset that may scale, in dwarf numbers |
| [`Ruled`](#ruled) | `rec` | a frame rule at the statement it takes effect before, an expression's bytes in the builder's texts |
| [`Order`](#order) | `rec` | a label's place in the order labels are numbered by |
| [`Counter`](#counter) | `rec` | the next number a stem gives |
| [`Extent`](#extent) | `rec` | how many members and literal bytes `values` hold, within them too, refused when a symbol names no label or a list nests |
| [`Measured`](#measured) | `rec` | what an instruction of a sequence measured |
| [`Shaped`](#shaped) | `rec` | the forms of a sequence as `put` writes it |
| [`TraitSection`](#traitsection) | `rec` | a section the object's format holds its traits in, as the source wrote it |
| [`Frame`](#frame) | `rec` | a frame as stated, for a reader of the record such as the listing |
| [`Rule`](#rule) | `rec` | a frame rule as stated, at the statement it takes effect before |
| [`Folded`](#folded) | `rec` | an immediate's symbol folded by the set's folds |
| [`Aimed`](#aimed) | `rec` | a label plus an addend |
| [`Formed`](#formed) | `rec` | what a form came to |
| [`Spread`](#spread) | `rec` | the labels a difference stands for through their equates, and where the current pass places them |
| [`Based`](#based) | `rec` | the symbol of an atom and the fragment it is placed before |
| [`Atom`](#atom) | `rec` | an exposed placed label in the index of atoms: its section, the fragment it precedes and the order it was placed in |
| [`Placing`](#placing) | `rec` | a relocation of the encoded builder by its place: a statement's, by its index among the pending, or one stated by itself, by its index among the direct |
| [`Marked`](#marked) | `def` | what a section holds where a mapping symbol was last written |
| [`Opened`](#opened) | `rec` | what a section was opened as, its name aside the rest of its spec |
| [`StatedFact`](#statedfact) | `rec` | a fact an instruction the set reads as what it states stated (`stating`) |
| [`Written`](#written) | `rec` | an instruction of the statement record, as it was written |
| [`Measure`](#measure) | `rec` | a difference of labels as data |
| [`Stated`](#stated) | `tag` | what a statement of the record is |
| [`Statement`](#statement) | `rec` | a statement of a section as the caller wrote it, which is what the builder encodes from |
| [`Spot`](#spot) | `rec` | where a label is placed in the statement record |
| [`Stem`](#stem) | `rec` | the spelling of a label with no name of its own that the object names: a stem and a number following it |

| Functions | |
| :--- | :--- |
| [`coded`](#coded-1) | the row `of` is encoded by |
| [`of_set`](#of_set) | whether `ctx` is of the set's catalog and axes |
| [`modes_at`](#modes_at) | the assembler modes fragment `f` was written under, which every computation over it reads, as a marker that holds only under some modes |
| [`datum_slot`](#datum_slot) | the slot of a datum's basis and width among the builder's data kinds |
| [`pair_slot`](#pair_slot) | the slot of a difference pair of encoding `how` and `width` among the builder's pairs, a fixed width's its width |
| [`name_of`](#name_of) | the id of `s`'s bytes among the object's names, a new name interned, and every name given its label and section slots |
| [`name_bytes`](#name_bytes) | the id of the `n` bytes at `p` among the object's names, as `name_of` makes it |
| [`slotted`](#slotted) | the label and section slots of every name below `count`, empty for those the builder gave neither, as the object's names hold names its maker or a finish interned besides the builder's |
| [`label_called`](#label_called) | the label named `id`, operand.NO_SYMBOL for a name no label has |
| [`section_titled`](#section_titled) | the first section named `id` and not apart, its index plus one, 0 for a name no such section has |
| [`name_at`](#name_at) | the bytes of the object's name `id`, valid until the next name is interned |
| [`find_name`](#find_name) | the object's name of the `n` bytes at `p`, none when it holds no such name |
| [`mark_of`](#mark_of) | the state of label `l`, none for operand.NO_SYMBOL or a handle past the builder's labels |
| [`target`](#target) | a symbolic value naming `l` plus `addend`, of the operand's own fixup kind |
| [`names_label`](#names_label) | whether symbol handle `id` names a label of the builder |
| [`kept_text`](#kept_text) | `bytes` copied into the builder's texts, with a nul after them when `nul`, as a span of them |
| [`ordered`](#ordered) | the low `width` bytes of `value` into `out`, in the set's byte order, as every integer the builder writes is |
| [`offset_at`](#offset_at) | the offset of fragment `at` of `area` in the current pass, its end for its fragment count |
| [`gap`](#gap-1) | the gap an alignment at `offset` pads, its span `length` bytes long where it states one |
| [`kind_of`](#kind_of) | the relocation kind of fixup kind `kind`, nil when the set binds none |
| [`written_kind`](#written_kind) | the fixup kind fixup kind `kind` is written as for a symbol the instruction states `addend` to, its binding's added kind under the object's format where the addend is not zero, else itself |
| [`settled`](#settled) | whether no instruction the linker may resize lies between fragments `x` and `y` of `area` |
| [`preemptible`](#preemptible) | whether other objects may preempt `m`, so only the linker knows where it is |
| [`is_lines`](#is_lines) | whether `m` is the line table (`Value.lines`), which no symbol of the object names |
| [`known`](#known) | whether a relocation can name `m`: it is placed, has a value, or other objects define it |
| [`through`](#through) | the label `id` plus `addend` stands for through its equates, every equate when `exposed` and else those of labels the object does not hold as symbols, none for a cycle |
| [`home_of`](#home_of) | the label whose place label `id` names: the label its own definition moved to when `finish` moved it, else itself |
| [`fits`](#fits) | whether `v` fits `width` bytes, read as signed or unsigned |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RAISED_BASE` | `u32` | `0x8000_0000` | the first section handle of a section the format holds the traits in, as elf's `.note.gnu.property`, which is no section of the object: the source writes it as data and the builder raises its bytes into the object's traits |
| `STARTING` | `u32` | `0xFFFF_FFFF` | the handle of the starting section `begin` names, which is no section of the object until something is written to it, a label is placed in it or a section of its name is opened, and then stands for that section |

## Types

### Section

```mach
pub def Section: u32
```

a section of the builder, by its index, which is also its index in the finished object

### Label

```mach
pub def Label: u32
```

a label, its id the symbol handle a symbolic operand carries, never operand.NO_SYMBOL

### Spec

```mach
pub rec Spec {
    name:        opt[str];
    kind:        *mink.model.section.Kind;
    flags:       mink.model.section.Flags;
    disposition: *mink.model.section.Disposition;
    entsize:     u64;
    apart:       bool;
    priority:    opt[u32];
}
```

what a new section is

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `opt[str]` | its name, none for a section of its kind alone, which the format names when it writes it and which is re-entered by the handle `make` returns, or by an open the format spells alike, never by a name |
| `kind` | `*mink.model.section.Kind` | the role it plays |
| `flags` | `mink.model.section.Flags` | the flags it carries, its kind's or more |
| `disposition` | `*mink.model.section.Disposition` | how garbage collection treats it |
| `entsize` | `u64` | the size of each entry of a section of entries, as strings to merge, 0 for none |
| `apart` | `bool` | whether a section is kept apart from the others of its name or key, never found by it and re-entered by the handle `make` returns alone |
| `priority` | `opt[u32]` | where a table of functions the loader runs orders among the tables of its kind, a lower one first, none for one of no priority and for every other section |

### Exposure

```mach
pub rec Exposure {
    binding:    *mink.model.symbol.Binding;
    visibility: *mink.model.symbol.Visibility;
    kind:       *mink.model.symbol.Kind;
    size:       Size;
}
```

what makes a label a symbol of the object

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `*mink.model.symbol.Binding` | how far it is visible across objects |
| `visibility` | `*mink.model.symbol.Visibility` | how far it is visible across images |
| `kind` | `*mink.model.symbol.Kind` | what it names |
| `size` | `Size` | its size |

### Description

```mach
pub rec Description {
    kind: *mink.model.symbol.Kind;
    size: Size;
}
```

what a label that is no symbol of its own states of itself, which the symbol it becomes carries when the object
keeps one for it

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `*mink.model.symbol.Kind` | what it names |
| `size` | `Size` | its size |

### Difference

```mach
pub rec Difference {
    plus:   Label;
    minus:  Label;
    addend: i64;
}
```

the difference of two labels plus an addend, measured once laid out

| Field | Type | |
| :--- | :--- | :--- |
| `plus` | `Label` | the label added |
| `minus` | `Label` | the label subtracted |
| `addend` | `i64` | the constant added |

### Size

```mach
pub tag Size: u8 {
    none;
    fixed:    u64;
    measured: Difference;
}
```

a symbol's size

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no size is stated |
| `fixed` | `u64` | this many bytes |
| `measured` | `Difference` | the distance between two labels of one section, as `.size f, . - f` states it |

### Align

```mach
pub rec Align {
    boundary: u64;
    fill:     opt[u8];
    max:      opt[u64];
    span:     opt[Label];
}
```

an alignment

| Field | Type | |
| :--- | :--- | :--- |
| `boundary` | `u64` | the alignment in bytes, a power of two |
| `fill` | `opt[u8]` | the byte it pads with, absent for the section's own: the set's code fill in code, zeros elsewhere. it is the padding of alignment masc lays out as asked. code alignment the linker realigns is padded with the set's nops under its realign marker whatever the fill, and `realigned_all` lists which those are |
| `max` | `opt[u64]` | the most bytes it pads, absent for no limit. a gap past it is not padded |
| `span` | `opt[Label]` | the label ending the code the alignment starts, absent for none. the alignment then pads only where that code would otherwise reach into one more boundary-sized block than its length needs, so it pads at most its length less one, modulo the boundary, as the settled layout measures it |

### Reference

```mach
pub rec Reference {
    target: Label;
    addend: i64;
    width:  u8;
    basis:  masc.core.fixup.Basis;
    kind:   masc.core.operand.FixupKind;
}
```

a symbol's address or distance as data

| Field | Type | |
| :--- | :--- | :--- |
| `target` | `Label` | the label it refers to |
| `addend` | `i64` | added to the label's value |
| `width` | `u8` | its width in bytes |
| `basis` | `masc.core.fixup.Basis` | what its value is measured from |
| `kind` | `masc.core.operand.FixupKind` | the fixup kind it is relocated by, operand.NO_FIXUP for its basis's and width's own: a kind a specifier of the set's spells on a datum of that basis and width under the object's format, as x86's `@DTPOFF` on a 32-bit datum is a thread-local variable's offset in its module's block |

### Formatted

```mach
pub rec Formatted {
    format: *masc.core.source.Format;
    inst:   masc.core.inst.Inst;
}
```

an instruction stated by a format of the source dialect's instruction directive (`core_source.Insns`), as risc-v's
`.insn r 0x33, 0, 0, a0, a1, a2`

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*masc.core.source.Format` | the format |
| `inst` | `masc.core.inst.Inst` | the format's row and the values given it |

### Realigned

```mach
pub rec Realigned {
    section: Section;
    offset:  u64;
    length:  u64;
    fill:    opt[u8];
}
```

an alignment the linker realigns, as the layout placed it

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `Section` | the section it is in |
| `offset` | `u64` | where its padding starts |
| `length` | `u64` | how many bytes of padding it holds, its worst case |
| `fill` | `opt[u8]` | the fill byte it was asked for, which its padding does not use |

### Realignments

```mach
pub rec Realignments {
    at:  *Realigned;
    len: usize;
}
```

the alignments the linker realigns

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Realigned` | the first row, nil for none |
| `len` | `usize` | how many rows |

### Coded

```mach
pub tag Coded: u8 {
    catalog: *masc.core.row.Row;
    format:  *masc.core.source.Format;
}
```

what an instruction fragment is written as

| Case | Payload | |
| :--- | :--- | :--- |
| `catalog` | `*masc.core.row.Row` | a row of the set's catalog, as emitted |
| `format` | `*masc.core.source.Format` | a format of the source dialect's instruction directive |

### Code

```mach
pub rec Code {
    of:       Coded;
    values:   usize;
    count:    u32;
    members:  usize;
    literals: usize;
    marker:   masc.core.operand.FixupKind;
    marked:   bool;
    form:     masc.core.form.Form;
    relax:    opt[*masc.core.relax.Relaxation];
    initial:  u64;
    depth:    u32;
    run:      u32;
    plain:    bool;
    encoded:  usize;
}
```

an instruction fragment

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Coded` | what it is written as |
| `values` | `usize` | its values' first slot in the builder's values |
| `count` | `u32` | how many values |
| `members` | `usize` | its list members' first slot in the builder's members |
| `literals` | `usize` | its literal bytes' first byte in the builder's literals |
| `marker` | `masc.core.operand.FixupKind` | the marker fixup kind riding beside it as written, operand.NO_FIXUP for none |
| `marked` | `bool` | whether an instruction of its current form carries a marker, as the jal of a grown branch under relax, so the linker may resize it |
| `form` | `masc.core.form.Form` | the encoding form it is written in, which its grown forms do not carry |
| `relax` | `opt[*masc.core.relax.Relaxation]` | its row's relaxation, none for a row with no longer form |
| `initial` | `u64` | its length as emitted, with every symbol encoded as zero |
| `depth` | `u32` | how many relaxations it has grown by |
| `run` | `u32` | how many instructions its sequence holds from it, 1 for one written alone and 0 past a sequence's first |
| `plain` | `bool` | whether its values are scalars holding no symbol, so the layout moves nothing of it: it has no fixup, never grows, is the length it was emitted at and was admitted, as it stands, when it was emitted |
| `encoded` | `usize` | where a plain one's encoding, made once when it was emitted, starts in the builder's plains |

### Span

```mach
pub rec Span {
    start: usize;
    len:   usize;
}
```

bytes of the builder's data store

### Datum

```mach
pub rec Datum {
    fixup: masc.core.operand.FixupKind;
    ref:   Reference;
}
```

a datum fragment

| Field | Type | |
| :--- | :--- | :--- |
| `fixup` | `masc.core.operand.FixupKind` | the set-local fixup kind its basis and width take |
| `ref` | `Reference` | what it refers to |

### Gap

```mach
pub rec Gap {
    of:       Difference;
    width:    u8;
    encoding: masc.core.fixup.Encoding;
}
```

a difference fragment, a value the layout settles

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Difference` | the difference it holds |
| `width` | `u8` | its width in bytes, 0 for a leb128, whose length is its fragment's size |
| `encoding` | `masc.core.fixup.Encoding` | how it is written |

### Body

```mach
pub tag Body: u8 {
    code:       Code;
    data:       Span;
    zero:       u64;
    align:      Align;
    datum:      Datum;
    difference: Gap;
}
```

what a fragment is

| Case | Payload | |
| :--- | :--- | :--- |
| `code` | `Code` | an instruction |
| `data` | `Span` | bytes of the builder's data store |
| `zero` | `u64` | this many zero bytes |
| `align` | `Align` | an alignment |
| `datum` | `Datum` | a symbol's address or distance as data |
| `difference` | `Gap` | a difference of labels the layout settles |

### Fragment

```mach
pub rec Fragment {
    body:   Body;
    offset: u64;
    size:   u64;
    view:   *masc.core.state.Context;
    modes:  u32;
}
```

a fragment and where the current pass places it

| Field | Type | |
| :--- | :--- | :--- |
| `body` | `Body` | what it is |
| `offset` | `u64` | where the current pass places it in its section |
| `size` | `u64` | its length in the current pass |
| `view` | `*masc.core.state.Context` | the context it was written under, which admits, encodes, relaxes and fills it |
| `modes` | `u32` | the assembler modes it was written under, by their index among the builder's mode states |

### Area

```mach
pub rec Area {
    name:        opt[mink.base.table.Id[mink.base.intern.Name]];
    kind:        *mink.model.section.Kind;
    flags:       mink.model.section.Flags;
    disposition: *mink.model.section.Disposition;
    entsize:     u64;
    align:       u64;
    bits:        bool;
    code:        bool;
    fragments:   std.collections.vector.Vector[Fragment];
    marks:       std.collections.vector.Vector[u32];
    size:        u64;
    bytes:       std.collections.vector.Vector[u8];
    symbol:      opt[mink.base.table.Id[mink.model.object.Symbol]];
    group:       opt[mink.base.table.Id[mink.base.intern.Name]];
    rule:        *mink.model.group.Rule;
    owner:       opt[u32];
    copies:      bool;
    copying:     opt[u32];
    starting:    bool;
    apart:       bool;
    priority:    opt[u32];
}
```

a section's state

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `opt[mink.base.table.Id[mink.base.intern.Name]]` | its name in the builder's names, none for a nameless section |
| `kind` | `*mink.model.section.Kind` | the role it plays |
| `flags` | `mink.model.section.Flags` | the flags it carries |
| `disposition` | `*mink.model.section.Disposition` | how garbage collection treats it |
| `entsize` | `u64` | the size of each of its entries, 0 for none |
| `align` | `u64` | the largest alignment asked of it, 1 for none |
| `bits` | `bool` | whether it holds bytes, from its kind's roles |
| `code` | `bool` | whether it holds code, from its flags |
| `fragments` | `std.collections.vector.Vector[Fragment]` | its fragments in order, its cursor their end |
| `marks` | `std.collections.vector.Vector[u32]` | per fragment, how many marked instructions come before it, so a span's markers are one subtraction |
| `size` | `u64` | its length in the current pass |
| `bytes` | `std.collections.vector.Vector[u8]` | its encoded bytes once finished |
| `symbol` | `opt[mink.base.table.Id[mink.model.object.Symbol]]` | the object's symbol for the section, made when a relocation needs it |
| `group` | `opt[mink.base.table.Id[mink.base.intern.Name]]` | the signature of the comdat group it is in, none for a section in none |
| `rule` | `*mink.model.group.Rule` | the rule its group keeps a copy by, the associative rule for a section kept with its owner, in no group and of no owner the rule of the selection its own symbol leads, nil for a section under no selection |
| `owner` | `opt[u32]` | the index of the section it is ordered after when linked, none for a section of no link order, and for an associative section the leader it is kept with |
| `copies` | `bool` | whether it is the section of its kind that copies of merged definitions are atoms of, where the dialect holds copies so |
| `copying` | `opt[u32]` | the copy, an index among the builder's, whose atom the next label placed in it starts |
| `starting` | `bool` | the next label placed in it starts an item, a symbol of its own (`section.begin_item`) |
| `apart` | `bool` | whether it was opened apart, so no later open enters it |
| `priority` | `opt[u32]` | where a table of functions the loader runs orders among the tables of its kind, as its spec states |

### Equate

```mach
pub rec Equate {
    target: u32;
    addend: i64;
}
```

another label plus an addend, which a label stands for

### Fallback

```mach
pub rec Fallback {
    target: u32;
    search: *mink.model.symbol.Search;
    moved:  bool;
}
```

the label that defines a weak external when nothing else does, and how the link looks for a definition before it
stands in, as a coff weak external's record names its target and its search characteristic

| Field | Type | |
| :--- | :--- | :--- |
| `target` | `u32` | the label that stands in, a symbol of the object in its own right |
| `search` | `*mink.model.symbol.Search` | how the link searches first, as mink's anti-dependency, which binds an arm64ec function's plain name to its `#name` definition unless a definition of the plain name is linked |
| `moved` | `bool` | whether the target holds the weak label's own definition, moved there by `finish`, so the target's place is the one the weak label names wherever it names a place (`home_of`) |

### Bridged

```mach
pub rec Bridged {
    symbol: Label;
    thunk:  Label;
    role:   *mink.model.bridge.Role;
}
```

the thunk that bridges a symbol between the two conventions of an image holding code of two, as an arm64ec object
pairs a function with its entry thunk, each label a symbol of the object in its own right

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `Label` | the label the thunk serves: the function an entry thunk enters, or the callee an exit thunk leaves for |
| `thunk` | `Label` | the thunk's label |
| `role` | `*mink.model.bridge.Role` | what the thunk is to the symbol, a row of mink's bridge roles |

### Value

```mach
pub tag Value: u8 {
    absolute: u64;
    common:   mink.model.object.Common;
    equate:   Equate;
    fallback: Fallback;
    lines;
}
```

a label's value when it is not placed

| Case | Payload | |
| :--- | :--- | :--- |
| `absolute` | `u64` | this number |
| `common` | `mink.model.object.Common` | common storage of a size and an alignment, which the linker allocates |
| `equate` | `Equate` | another label plus an addend, as `.set alias, f + 4` makes one |
| `fallback` | `Fallback` | whatever the link defines it as, else another label, as `.weak_anti_dep f` with `.set f, "#f"` makes one |
| `lines` |  | the start of the line table the object's format writes the object's line records to, which is no symbol, so only a relocation names it (`mink.model.object.Target`) |

### Mark

```mach
pub rec Mark {
    name:      opt[mink.base.table.Id[mink.base.intern.Name]];
    stem:      str;
    number:    u32;
    exposure:  opt[Exposure];
    described: opt[Description];
    defined:   bool;
    section:   u32;
    fragment:  u32;
    order:     u32;
    value:     opt[Value];
    size:      opt[u64];
    symbol:    opt[mink.base.table.Id[mink.model.object.Symbol]];
    thread:    bool;
    copy:      opt[u32];
    address:   bool;
    entry:     bool;
    retained:  bool;
    marks:     u64;
}
```

a label's state

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `opt[mink.base.table.Id[mink.base.intern.Name]]` | its name in the builder's names, none for an anonymous label |
| `stem` | `str` | the stem an unnamed label was made with, its number following in the object, nil for the stem `stem_for` gives a label made anonymous |
| `number` | `u32` | that number, by place among the labels of its stem, skipping those named labels spell, once finished |
| `exposure` | `opt[Exposure]` | what makes it a symbol, none for a local label |
| `described` | `opt[Description]` | the kind and size of a label with no exposure, none when none are stated |
| `defined` | `bool` | whether it is placed |
| `section` | `u32` | the section it is placed in |
| `fragment` | `u32` | the fragment it precedes, the section's fragment count for its end |
| `order` | `u32` | when it was placed among every label placed, which orders the labels placed before one fragment |
| `value` | `opt[Value]` | what it is when it is not placed, none for a label placed or never given one |
| `size` | `opt[u64]` | its size once finished, from its exposure |
| `symbol` | `opt[mink.base.table.Id[mink.model.object.Symbol]]` | the object's symbol for it, once finished |
| `thread` | `bool` | whether a thread-local relocation names it, once finished |
| `copy` | `opt[u32]` | the copy, an index among the builder's, whose atom it starts, where the dialect holds copies as atoms |
| `address` | `bool` | whether its address is significant (`build.addressed`), which its symbol carries whenever it is made |
| `entry` | `bool` | whether it is stated an alternate entry (`label.enter`), so it starts no atom |
| `retained` | `bool` | whether a link keeps it unreferenced (`label.retain`) |
| `marks` | `u64` | the bits of the format's own it is marked by (`label.mark_symbol`) |

### Release

```mach
pub rec Release {
    env:     *mink.catalog.os.Env;
    version: mink.catalog.os.Version;
    sdk:     opt[mink.catalog.os.Version];
    minimum: bool;
}
```

the system an object is built for and the versions it states (`build.release`)

| Field | Type | |
| :--- | :--- | :--- |
| `env` | `*mink.catalog.os.Env` | the environment of the system, as macos |
| `version` | `mink.catalog.os.Version` | the oldest version of the system the object runs on |
| `sdk` | `opt[mink.catalog.os.Version]` | the version of the SDK it was built with, none for none stated |
| `minimum` | `bool` | whether the format's older command states them, mach-o's minimum version command of the system |

### Copied

```mach
pub rec Copied {
    signature: mink.base.table.Id[mink.base.intern.Name];
    group:     opt[mink.base.table.Id[mink.model.object.Group]];
}
```

a copy of a merged definition the object holds (mink.model.merged)

| Field | Type | |
| :--- | :--- | :--- |
| `signature` | `mink.base.table.Id[mink.base.intern.Name]` | the copy signature of its name and identity, in the builder's names |
| `group` | `opt[mink.base.table.Id[mink.model.object.Group]]` | the object's group of it, once finished, where the dialect holds copies as atoms |

### Aim

```mach
pub tag Aim: u8 {
    label: u32;
    nothing;
}
```

what a relocation names

| Case | Payload | |
| :--- | :--- | :--- |
| `label` | `u32` | a label |
| `nothing` |  | nothing, for a marker |

### Waiting

```mach
pub rec Waiting {
    label:   u32;
    section: u32;
    end:     bool;
}
```

a place waiting for the next instruction or data of a section

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `u32` | the label the place becomes |
| `section` | `u32` | the section |
| `end` | `bool` | whether the section's end is the place when none follows |

### Snapshot

```mach
pub rec Snapshot {
    labels: usize;
    names:  usize;
}
```

the lengths a refused finish truncates back to

| Field | Type | |
| :--- | :--- | :--- |
| `labels` | `usize` | the labels |
| `names` | `usize` | the names of the object |

### Moved

```mach
pub rec Moved {
    id:   u32;
    mark: Mark;
}
```

a label as it was before `finish` moved its definition, kept to put back when the finish is refused

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | the label |
| `mark` | `Mark` | its state then |

### Writer

```mach
pub rec Writer {
    name:    str;
    context: ptr;
    record:  fun(ptr, *Builder, *mink.model.object.Object) err[Refusal];
}
```

something that states records on the object, at the final places of what facts were attached to, as the line
records are

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it records |
| `context` | `ptr` | its state, which the caller owns and keeps until the builder is released |
| `record` | `fun(ptr, *Builder, *mink.model.object.Object) err[Refusal]` | what it states on the object once the object is made from the final layout, as records of mink's model at the places `place_of` reads. the builder is closed while it runs, as a finished one is, so nothing it does can change what the object was made from  a finish is all or none: when the encode or a record fails, the object with every record on it is released, so a writer records again from a clean state and need not be idempotent |

### Direct

```mach
pub rec Direct {
    section: u32;
    at:      opt[Label];
    offset:  u64;
    kind:    *mink.model.reloc.Kind;
    target:  opt[Label];
    addend:  i64;
    place:   u64;
}
```

a relocation stated by itself, as `.reloc offset, name, target` states one, which the object
keeps as stated, its place encoded as the statements around it encode it: the builder folds it into no field and it
changes no layout

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section it patches |
| `at` | `opt[Label]` | the label its place is at, none for the section's start |
| `offset` | `u64` | its place past that |
| `kind` | `*mink.model.reloc.Kind` | what it computes |
| `target` | `opt[Label]` | the label it names, none for nothing, as a marker names nothing |
| `addend` | `i64` | its addend |
| `place` | `u64` | its offset in its section, once finished |

### Pending

```mach
pub rec Pending {
    section: u32;
    offset:  u64;
    kind:    *mink.model.reloc.Kind;
    aim:     Aim;
    addend:  i64;
    minus:   u32;
}
```

a relocation found by the last encode, before the object exists

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section it patches |
| `offset` | `u64` | its place in that section |
| `kind` | `*mink.model.reloc.Kind` | what it computes |
| `aim` | `Aim` | what it names |
| `addend` | `i64` | its addend |
| `minus` | `u32` | the label a difference kind subtracts, as mach-o's subtractor pair subtracts it, 0 for none |

### Builder

```mach
pub rec Builder {
    a:         *std.allocator.Allocator;
    formats:   *mink.format.registry.Registry;
    format:    *mink.catalog.format.Format;
    naming:    *mink.format.contract.Naming;
    cut:       mink.format.contract.Cut;
    abi:       *mink.catalog.arch.Abi;
    chosen:    bool;
    encoded:   std.collections.vector.Vector[mink.format.contract.Encoded];
    set:       *masc.core.set.Set;
    object:    *masc.core.state.Context;
    from:      *masc.core.state.Context;
    view:      *masc.core.state.Context;
    views:     std.collections.vector.Vector[*masc.core.state.Context];
    arch:      *mink.catalog.arch.Arch;
    kinds:     std.collections.vector.Vector[*mink.model.reloc.Kind];
    added:     std.collections.vector.Vector[masc.core.operand.FixupKind];
    relocs:    res[mink.format.registry.Relocations, mink.base.fail.Fail];
    data_kind: [18]masc.core.operand.FixupKind;
    adds:      [PAIR_SLOTS]masc.core.operand.FixupKind;
    subs:      [PAIR_SLOTS]masc.core.operand.FixupKind;
    areas:     std.collections.vector.Vector[Area];
    current:   opt[usize];
    start:     opt[Spec];
    started:   opt[u32];
    labels:    std.collections.vector.Vector[Mark];
    out:       mink.model.object.Object;
    named:     std.collections.vector.Vector[u32];
    titled:    std.collections.vector.Vector[u32];
    values:    std.collections.vector.Vector[masc.core.operand.Value];
    members:   std.collections.vector.Vector[masc.core.operand.Value];
    literals:  std.collections.vector.Vector[u8];
    data:      std.collections.vector.Vector[u8];
    plains:    std.collections.vector.Vector[u8];
    scratch:   std.collections.vector.Vector[u8];
    fixups:    std.collections.vector.Vector[masc.core.field.Fixup];
    pending:   std.collections.vector.Vector[Pending];
    realigns:  std.collections.vector.Vector[Realigned];
    said:      std.collections.vector.Vector[Said];
    texts:     std.collections.vector.Vector[u8];
    raised:    std.collections.vector.Vector[Raised];
    sources:   std.collections.vector.Vector[mink.base.table.Id[mink.base.intern.Name]];
    called:    std.collections.vector.Vector[u8];
    waiting:   std.collections.vector.Vector[Waiting];
    writers:   std.collections.vector.Vector[Writer];
    cts:       std.collections.vector.Vector[Ct];
    regions:   std.collections.vector.Vector[Region];
    hints:     std.collections.vector.Vector[Hint];
    frames:    std.collections.vector.Vector[Framed];
    rules:     std.collections.vector.Vector[Ruled];
    kept:      std.collections.vector.Vector[Cfa];
    frame_to:  opt[mink.model.frame.Destinations];
    bridges:   std.collections.vector.Vector[Bridged];
    defined:   opt[Label];
    mapping:   opt[*mink.format.pair.Mapping];
    modes:     masc.core.mode.State;
    states:    std.collections.vector.Vector[masc.core.mode.State];
    state:     u32;
    passes:    u32;
    direct:    std.collections.vector.Vector[Direct];
    told:      std.collections.vector.Vector[Told];
    finished:  bool;
    given:     bool;
    placings:  u32;
    atoms:     std.collections.vector.Vector[Atom];
    copies:    std.collections.vector.Vector[Copied];
    release:   opt[Release];
    signified: bool;
    dialect:   *masc.format.dialect.Dialect;
    stats:     *masc.build.stats.Stats;
    one:       masc.core.relax.Emitted;
    packed:    masc.core.relax.Emitted;
    formed:    [relax.MAX_STEPS]masc.core.relax.Emitted;
}
```

the builder of one object

its fields are the builder parts' own (masc.build and masc.build.*): every other module, in masc or a dependent,
reads a builder through their calls, as `masc.build.set_of` or `masc.build.label.label_count`, and never a field

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator everything lives in |
| `formats` | `*mink.format.registry.Registry` | the format registry the object's format facts are read from, borrowed |
| `format` | `*mink.catalog.format.Format` | the object's format |
| `naming` | `*mink.format.contract.Naming` | how the format names sections, whose conventions the source's sections take |
| `cut` | `mink.format.contract.Cut` | where a linker may cut the format's files, which bounds the references the layout resolves itself |
| `abi` | `*mink.catalog.arch.Abi` | the caller's abi row, the object's conventions, nil until `traits` names one and for an architecture with none |
| `chosen` | `bool` | whether `traits` named it |
| `encoded` | `std.collections.vector.Vector[mink.format.contract.Encoded]` | the axes the format encodes for the architecture, each with whether the object must state it |
| `set` | `*masc.core.set.Set` | the instruction set |
| `object` | `*masc.core.state.Context` | the builder's own copy of the object's context, the selection the caller states at the state the architecture starts it at, with its view of the set's register file, and the object's typed stream |
| `from` | `*masc.core.state.Context` | the caller's context `object` was copied from, which the builder never writes and reads as `object` |
| `view` | `*masc.core.state.Context` | the context what is emitted next is written under, `object` or another the source states |
| `views` | `std.collections.vector.Vector[*masc.core.state.Context]` | every context other than `object` the source put in force, once each, in the order first put |
| `arch` | `*mink.catalog.arch.Arch` | the architecture of the object |
| `kinds` | `std.collections.vector.Vector[*mink.model.reloc.Kind]` | each fixup kind's relocation kind, indexed by the kind, nil when unbound |
| `added` | `std.collections.vector.Vector[masc.core.operand.FixupKind]` | each fixup kind's kind written where the instruction states an addend under the object's format, indexed by the kind, NO_FIXUP when it is written as itself |
| `relocs` | `res[mink.format.registry.Relocations, mink.base.fail.Fail]` | the object's format's relocation rows for the architecture, which every relocation's kind must map to, the registry's refusal for a format with none |
| `data_kind` | `[18]masc.core.operand.FixupKind` | each datum's fixup kind, indexed by basis then width, operand.NO_FIXUP for none |
| `adds` | `[PAIR_SLOTS]masc.core.operand.FixupKind` | per difference encoding and width (`pair_slot`), the fixup kind adding the label added, operand.NO_FIXUP for none |
| `subs` | `[PAIR_SLOTS]masc.core.operand.FixupKind` | per difference encoding and width, the fixup kind subtracting the label subtracted, operand.NO_FIXUP for none |
| `areas` | `std.collections.vector.Vector[Area]` | the sections |
| `current` | `opt[usize]` | the current section's index, none before one is switched to, STARTING while it is the starting section and that is not yet opened |
| `start` | `opt[Spec]` | the starting section `begin` names, opened as `make` opens it when first written, none for no starting section |
| `started` | `opt[u32]` | the index the starting section was opened at, none until it is |
| `labels` | `std.collections.vector.Vector[Mark]` | the labels, label id less one |
| `out` | `mink.model.object.Object` | the object being built, made with the builder, whose names are every name the builder interns beside those its maker gave it or a finish interned, the builder's own until `take` hands it over |
| `named` | `std.collections.vector.Vector[u32]` | per name of the object, the label of that name, operand.NO_SYMBOL for none, ending before the names the builder never gave a label or a section |
| `titled` | `std.collections.vector.Vector[u32]` | per name of the object, the first section of that name, its index plus one, 0 for none, as long as `named` |
| `values` | `std.collections.vector.Vector[masc.core.operand.Value]` | the operand values of every instruction |
| `members` | `std.collections.vector.Vector[masc.core.operand.Value]` | the members of every list value |
| `literals` | `std.collections.vector.Vector[u8]` | the bytes of every literal value |
| `data` | `std.collections.vector.Vector[u8]` | the bytes of every data fragment |
| `plains` | `std.collections.vector.Vector[u8]` | the bytes of every plain instruction's encoding |
| `scratch` | `std.collections.vector.Vector[u8]` | room to encode into while measuring |
| `fixups` | `std.collections.vector.Vector[masc.core.field.Fixup]` | room for the fixups of an encode |
| `pending` | `std.collections.vector.Vector[Pending]` | the relocations of the last encode |
| `realigns` | `std.collections.vector.Vector[Realigned]` | the alignments the linker realigns in the last layout, in section order and then offset order |
| `said` | `std.collections.vector.Vector[Said]` | the traits the source states, one per axis |
| `texts` | `std.collections.vector.Vector[u8]` | the bytes of the texts the records keep, trait texts, fact data and frame rule expressions among them |
| `raised` | `std.collections.vector.Vector[Raised]` | the sections the format holds the traits in that the source wrote, raised into traits at finish |
| `sources` | `std.collections.vector.Vector[mink.base.table.Id[mink.base.intern.Name]]` | the names of the source files the object states, in the order stated |
| `called` | `std.collections.vector.Vector[u8]` | the object's name, which its maker states is no other object's in a link, empty until `name_object` names it |
| `waiting` | `std.collections.vector.Vector[Waiting]` | the places waiting for the next instruction or data of a section |
| `writers` | `std.collections.vector.Vector[Writer]` | what states records on the finished object, in the order they were added |
| `cts` | `std.collections.vector.Vector[Ct]` | the ranges marked as built to run in constant time, the last open while `ct_end` is awaited |
| `regions` | `std.collections.vector.Vector[Region]` | the data regions, the last open while its end is awaited (`masc.build.region`) |
| `hints` | `std.collections.vector.Vector[Hint]` | the linker hints, in the order stated (`masc.build.hint`) |
| `frames` | `std.collections.vector.Vector[Framed]` | the frames of the functions stated, the last open while `cfi_end` is awaited |
| `rules` | `std.collections.vector.Vector[Ruled]` | the rules of every frame, each at the statement it precedes |
| `kept` | `std.collections.vector.Vector[Cfa]` | the canonical frame addresses the open frame remembered, the last remembered last |
| `frame_to` | `opt[mink.model.frame.Destinations]` | the tables the frames are written to, none for the format's default |
| `bridges` | `std.collections.vector.Vector[Bridged]` | the thunks that bridge labels between the conventions of an image holding code of two, in the order stated |
| `defined` | `opt[Label]` | the label placed last, which `placed_here` answers while nothing is written after it |
| `mapping` | `opt[*mink.format.pair.Mapping]` | the mapping symbols written, the (format, architecture) pair's (`mink.format.pair.Mapping`), none where it states none or expects none |
| `modes` | `masc.core.mode.State` | the assembler modes the next statement is read under, each at its initial value until changed |
| `states` | `std.collections.vector.Vector[masc.core.mode.State]` | every value the modes have held, a new one recorded each time a mode changes, which fragments name by index |
| `state` | `u32` | the index of `modes` among `states` |
| `passes` | `u32` | how many passes the last layout took |
| `direct` | `std.collections.vector.Vector[Direct]` | the relocations stated by themselves, in the order stated |
| `told` | `std.collections.vector.Vector[Told]` | the facts instructions state of the object, in the order stated |
| `finished` | `bool` | whether the object was finished, so the statement record and the layout are final |
| `given` | `bool` | whether `take` handed the object over, after which the builder holds an empty one and reads no name |
| `placings` | `u32` | how many times a label has been placed, the order the next is placed in |
| `atoms` | `std.collections.vector.Vector[Atom]` | the exposed placed labels that are no alternate entry by section, fragment and the order placed, where the format's files are cut at their symbols (`contract.Cut.symbols`), made by each layout |
| `copies` | `std.collections.vector.Vector[Copied]` | the copies of merged definitions the object holds, one per copy signature, in the order first opened |
| `release` | `opt[Release]` | the system and versions the object is built for, none until a source states them (`build.release`) |
| `signified` | `bool` | whether a source states which symbols' addresses are significant (`build.signify`), so the finished object states its significance |
| `dialect` | `*masc.format.dialect.Dialect` | the assembly dialect of the object's format and architecture, which spells the labels the builder names, nil for a format masc states no dialect of |
| `stats` | `*masc.build.stats.Stats` | where the layout and encode times are recorded, nil to measure nothing |
| `one` | `masc.core.relax.Emitted` | the instruction `emit` is writing |
| `packed` | `masc.core.relax.Emitted` | a shorter form being tried for one |
| `formed` | `[relax.MAX_STEPS]masc.core.relax.Emitted` | the forms chosen for the instructions being written. these three are scratch, reused from one instruction to the next so none is zeroed for each |

### Raised

```mach
pub rec Raised {
    name:  mink.base.table.Id[mink.base.intern.Name];
    bytes: std.collections.vector.Vector[u8];
}
```

a section the format holds the traits in, its name and the bytes the source wrote in it

### Said

```mach
pub rec Said {
    axis:    *mink.catalog.trait.Axis;
    setting: mink.catalog.trait.Setting;
    text:    Span;
    spelled: opt[Spelling];
    by_row:  bool;
}
```

a trait the source states, its text, for a text axis, in the builder's texts

| Field | Type | |
| :--- | :--- | :--- |
| `axis` | `*mink.catalog.trait.Axis` | the axis |
| `setting` | `mink.catalog.trait.Setting` | the value, a text's bytes in `text` and not here |
| `text` | `Span` | the bytes of a text |
| `spelled` | `opt[Spelling]` | how the source spelled it by the format's attribute tag, none when it named the axis itself |
| `by_row` | `bool` | whether an instruction the set reads as what it states stated it (`stating`) |

### Told

```mach
pub rec Told {
    fact:  masc.core.stating.Fact;
    value: u64;
    data:  opt[Span];
}
```

a fact an instruction states of the object (`stating`), its data's bytes in the builder's texts

| Field | Type | |
| :--- | :--- | :--- |
| `fact` | `masc.core.stating.Fact` | the fact's format and key |
| `value` | `u64` | its value |
| `data` | `opt[Span]` | its data, none for a fact of a value alone |

### Spelling

```mach
pub rec Spelling {
    named:   bool;
    name:    Span;
    number:  u64;
    text:    bool;
    value:   Span;
    written: u64;
}
```

how the source spelled a trait it stated by the format's attribute tag, its bytes in the builder's texts

| Field | Type | |
| :--- | :--- | :--- |
| `named` | `bool` | whether the tag is by name, `name` then its bytes and a nul |
| `name` | `Span` | the tag's name |
| `number` | `u64` | the tag's number, for a tag by number |
| `text` | `bool` | whether the value is a text, `value` then its bytes |
| `value` | `Span` | the value's text |
| `written` | `u64` | the value's number, for a number |

### Spelled

```mach
pub rec Spelled {
    tag:     mink.format.contract.Tag;
    written: mink.format.contract.Written;
}
```

a trait the source stated by the object format's attribute tag, as it spelled it

| Field | Type | |
| :--- | :--- | :--- |
| `tag` | `mink.format.contract.Tag` | the tag, by name or number |
| `written` | `mink.format.contract.Written` | the value, a text's bytes valid until the builder is next written or released |

### Ct

```mach
pub rec Ct {
    section: u32;
    start:   u32;
    end:     u32;
    open:    bool;
}
```

a range of statements of one section marked as built to run in constant time

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section |
| `start` | `u32` | the statement it starts at |
| `end` | `u32` | the statement it ends before, while `open` is false |
| `open` | `bool` | whether `ct_end` is awaited |

### Region

```mach
pub rec Region {
    range: Ct;
    kind:  *masc.format.dialect.Region;
}
```

a range of statements of one section that hold data among its code

| Field | Type | |
| :--- | :--- | :--- |
| `range` | `Ct` | the statements |
| `kind` | `*masc.format.dialect.Region` | the kind of data |

### Hint

```mach
pub rec Hint {
    kind:   *masc.format.dialect.Hint;
    labels: [dialect.HINT_MOST]Label;
}
```

a few instructions a link may shorten together

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `*masc.format.dialect.Hint` | what they form |
| `labels` | `[dialect.HINT_MOST]Label` | the label before each, `kind.places` of them |

### Pointed

```mach
pub rec Pointed {
    label:    Label;
    indirect: bool;
}
```

a frame's pointer at label `label`, the routine's or table's address, or with `indirect` a slot of the object that
holds it

### Framed

```mach
pub rec Framed {
    function:    Label;
    section:     u32;
    start:       u32;
    end:         u32;
    rules:       usize;
    count:       usize;
    personality: opt[Pointed];
    lsda:        opt[Pointed];
    signal:      bool;
    open:        bool;
    cfa:         Cfa;
    depth:       u32;
    epilogue:    opt[u32];
}
```

the frame of one function, stated by `cfi_start`, its rules and `cfi_end`

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Label` | the label of the function |
| `section` | `u32` | the section it lies in |
| `start` | `u32` | the statement it starts at |
| `end` | `u32` | the statement it ends before |
| `rules` | `usize` | the first of its rules among the builder's |
| `count` | `usize` | how many |
| `personality` | `opt[Pointed]` | its personality routine |
| `lsda` | `opt[Pointed]` | its language specific data |
| `signal` | `bool` | whether it is a signal handler's |
| `open` | `bool` | whether `cfi_end` is awaited |
| `cfa` | `Cfa` | the canonical frame address its rules leave at the cursor |
| `depth` | `u32` | how many states its rules remember that none restores yet |
| `epilogue` | `opt[u32]` | the statement the open epilogue begins at, none while none is open |

### Cfa

```mach
pub rec Cfa {
    reg:      u16;
    fixed:    i64;
    scale:    i64;
    quantity: u16;
}
```

the canonical frame address an open frame's rules leave, as a register plus an offset that may scale, in dwarf numbers

| Field | Type | |
| :--- | :--- | :--- |
| `reg` | `u16` | the register it is from |
| `fixed` | `i64` | the bytes of the offset that do not scale |
| `scale` | `i64` | the multiple of the value of `quantity` the offset adds, 0 when it does not scale |
| `quantity` | `u16` | the register whose value scales the offset, read only when `scale` is nonzero |

### Ruled

```mach
pub rec Ruled {
    at:         u32;
    rule:       mink.model.frame.Rule;
    expression: Span;
}
```

a frame rule at the statement it takes effect before, an expression's bytes in the builder's texts

### Order

```mach
pub rec Order {
    section:  u32;
    fragment: u32;
    id:       u32;
}
```

a label's place in the order labels are numbered by

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | its section, NO_PLACE for one never placed |
| `fragment` | `u32` | the fragment it precedes |
| `id` | `u32` | the label |

### Counter

```mach
pub rec Counter {
    stem: str;
    next: u32;
}
```

the next number a stem gives

### Extent

```mach
pub rec Extent {
    members:  usize;
    literals: usize;
}
```

how many members and literal bytes `values` hold, within them too, refused when a symbol names no label or a list nests

### Measured

```mach
pub rec Measured {
    len:    usize;
    split:  u32;
    marker: masc.core.operand.FixupKind;
}
```

what an instruction of a sequence measured

| Field | Type | |
| :--- | :--- | :--- |
| `len` | `usize` | its length encoded |
| `split` | `u32` | the symbol of a fixup of it that covers more instructions than the sequence has left, operand.NO_SYMBOL for none |
| `marker` | `masc.core.operand.FixupKind` | the marker of the span of its fixups, operand.NO_FIXUP for none |

### Shaped

```mach
pub rec Shaped {
    chosen: *masc.core.relax.Emitted;
    lens:   [relax.MAX_STEPS]usize;
    total:  Extent;
    slots:  usize;
}
```

the forms of a sequence as `put` writes it

| Field | Type | |
| :--- | :--- | :--- |
| `chosen` | `*masc.core.relax.Emitted` | where the forms chosen are written, room for every instruction shaped |
| `lens` | `[relax.MAX_STEPS]usize` | each one's length as written, every symbol encoded as zero |
| `total` | `Extent` | the list members and literal bytes they hold |
| `slots` | `usize` | the operand values they hold |

### TraitSection

```mach
pub rec TraitSection {
    name:  View;
    bytes: View;
}
```

a section the object's format holds its traits in, as the source wrote it

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its name |
| `bytes` | `View` | the bytes written in it, valid until the builder is next written or released |

### Frame

```mach
pub rec Frame {
    function:    Label;
    section:     Section;
    start:       u32;
    end:         u32;
    rules:       usize;
    count:       usize;
    personality: opt[Pointed];
    lsda:        opt[Pointed];
    signal:      bool;
}
```

a frame as stated, for a reader of the record such as the listing

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Label` | the label of the function |
| `section` | `Section` | the section it lies in |
| `start` | `u32` | the statement it begins before |
| `end` | `u32` | the statement it ends before, the section's statement count for its end |
| `rules` | `usize` | the index of its first rule, which `rule_at` reads |
| `count` | `usize` | how many rules it states |
| `personality` | `opt[Pointed]` | its personality routine |
| `lsda` | `opt[Pointed]` | its language specific data |
| `signal` | `bool` | whether it is a signal handler's |

### Rule

```mach
pub rec Rule {
    at:   u32;
    rule: mink.model.frame.Rule;
}
```

a frame rule as stated, at the statement it takes effect before

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the statement of its frame's section |
| `rule` | `mink.model.frame.Rule` | the rule, an expression's bytes borrowed from the builder, valid until it is next written or released, an epilogue's span in statements of the section, its end past its return |

### Folded

```mach
pub rec Folded {
    fold:     *masc.core.fixup.Fold;
    distance: i64;
}
```

an immediate's symbol folded by the set's folds

| Field | Type | |
| :--- | :--- | :--- |
| `fold` | `*masc.core.fixup.Fold` | the fold of its fixup kind |
| `distance` | `i64` | the distance its SELF fold measures, from fragment `j` for a SELF fold and from the partner's own fragment for a PARTNER, which takes it whole |

### Aimed

```mach
pub rec Aimed {
    id:     u32;
    addend: i64;
}
```

a label plus an addend

### Formed

```mach
pub rec Formed {
    size:   u64;
    marked: bool;
}
```

what a form came to

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | the form's length |
| `marked` | `bool` | whether one of its steps carries a marker |

### Spread

```mach
pub rec Spread {
    plus:   Aimed;
    minus:  Aimed;
    p:      *Mark;
    q:      *Mark;
    shared: bool;
    value:  i64;
}
```

the labels a difference stands for through their equates, and where the current pass places them

| Field | Type | |
| :--- | :--- | :--- |
| `plus` | `Aimed` | the label added and the addend, through its equates |
| `minus` | `Aimed` | the label subtracted, through its equates, its addend taken into plus's |
| `p` | `*Mark` | plus's state |
| `q` | `*Mark` | minus's state |
| `shared` | `bool` | whether both are placed in one section |
| `value` | `i64` | the distance between them plus the addend in the current pass, when shared |

### Based

```mach
pub rec Based {
    symbol:   mink.base.table.Id[mink.model.object.Symbol];
    fragment: u32;
}
```

the symbol of an atom and the fragment it is placed before

### Atom

```mach
pub rec Atom {
    section:  u32;
    fragment: u32;
    order:    u32;
    id:       u32;
}
```

an exposed placed label in the index of atoms: its section, the fragment it precedes and the order it was placed in

### Placing

```mach
pub rec Placing {
    section: u32;
    offset:  u64;
    direct:  bool;
    index:   usize;
}
```

a relocation of the encoded builder by its place: a statement's, by its index among the pending, or one stated by
itself, by its index among the direct

### Marked

```mach
pub def Marked: u8
```

what a section holds where a mapping symbol was last written

| Field | Type | |
| :--- | :--- | :--- |
| `UNMARKED` |  | nothing marked yet |
| `CODE` |  | code, under the code mark last written |
| `DATA` |  | data |

### Opened

```mach
pub rec Opened {
    name:        opt[View];
    kind:        *mink.model.section.Kind;
    flags:       mink.model.section.Flags;
    disposition: *mink.model.section.Disposition;
    entsize:     u64;
}
```

what a section was opened as, its name aside the rest of its spec

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `opt[View]` | its name, none for a nameless section |
| `kind` | `*mink.model.section.Kind` | the role it plays |
| `flags` | `mink.model.section.Flags` | the flags it carries |
| `disposition` | `*mink.model.section.Disposition` | how garbage collection treats it |
| `entsize` | `u64` | the size of each of its entries, 0 for none |

### StatedFact

```mach
pub rec StatedFact {
    fact:  masc.core.stating.Fact;
    value: u64;
    data:  opt[View];
}
```

a fact an instruction the set reads as what it states stated (`stating`)

| Field | Type | |
| :--- | :--- | :--- |
| `fact` | `masc.core.stating.Fact` | its format and key |
| `value` | `u64` | its value |
| `data` | `opt[View]` | its data's bytes, none for a fact of a value alone |

### Written

```mach
pub rec Written {
    inst:   masc.core.inst.Inst;
    marker: masc.core.operand.FixupKind;
    run:    u32;
}
```

an instruction of the statement record, as it was written

| Field | Type | |
| :--- | :--- | :--- |
| `inst` | `masc.core.inst.Inst` | its row, in the form it was written in, and its values as given, symbols as symbols |
| `marker` | `masc.core.operand.FixupKind` | the marker fixup kind riding beside it, operand.NO_FIXUP for none |
| `run` | `u32` | how many instructions its sequence holds from it, 1 for one written alone and 0 past a sequence's first |

### Measure

```mach
pub rec Measure {
    of:       Difference;
    width:    u8;
    encoding: masc.core.fixup.Encoding;
}
```

a difference of labels as data

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Difference` | the difference |
| `width` | `u8` | its width in bytes, 0 for a leb128 |
| `encoding` | `masc.core.fixup.Encoding` | how it is written |

### Stated

```mach
pub tag Stated: u8 {
    code:       Written;
    format:     Formatted;
    data:       View;
    zero:       u64;
    align:      Align;
    datum:      Reference;
    difference: Measure;
}
```

what a statement of the record is

| Case | Payload | |
| :--- | :--- | :--- |
| `code` | `Written` | an instruction |
| `format` | `Formatted` | an instruction stated by a format of the source dialect's instruction directive |
| `data` | `View` | these bytes |
| `zero` | `u64` | this many zero bytes |
| `align` | `Align` | an alignment |
| `datum` | `Reference` | a symbol's address or distance as data |
| `difference` | `Measure` | a difference of labels as data |

### Statement

```mach
pub rec Statement {
    stated: Stated;
    view:   *masc.core.state.Context;
    modes:  *masc.core.mode.State;
    offset: u64;
}
```

a statement of a section as the caller wrote it, which is what the builder encodes from

| Field | Type | |
| :--- | :--- | :--- |
| `stated` | `Stated` | what it is |
| `view` | `*masc.core.state.Context` | the context it was written under, which admits, encodes, relaxes and fills it, its selection and state |
| `modes` | `*masc.core.mode.State` | the assembler modes it was written under, valid until the builder is next written or released |
| `offset` | `u64` | where the last layout placed it |

### Spot

```mach
pub rec Spot {
    section:   Section;
    statement: u32;
    order:     u32;
}
```

where a label is placed in the statement record

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `Section` | its section |
| `statement` | `u32` | the statement it precedes, the section's statement count for its end |
| `order` | `u32` | when it was placed among the labels of the builder, which orders those placed before one statement |

### Stem

```mach
pub rec Stem {
    stem:   str;
    number: u32;
}
```

the spelling of a label with no name of its own that the object names: a stem and a number following it

## Functions

### coded

```mach
pub fun coded(of: *Coded) *masc.core.row.Row
```

the row `of` is encoded by

### of_set

```mach
pub fun of_set(s: *masc.core.set.Set, ctx: *masc.core.state.Context) bool
```

whether `ctx` is of the set's catalog and axes

### modes_at

```mach
pub fun modes_at(b: *Builder, f: *Fragment) *masc.core.mode.State
```

the assembler modes fragment `f` was written under, which every computation over it reads, as a marker that holds only
under some modes

### datum_slot

```mach
pub fun datum_slot(basis: masc.core.fixup.Basis, width: u8) usize
```

the slot of a datum's basis and width among the builder's data kinds

### pair_slot

```mach
pub fun pair_slot(how: masc.core.fixup.Encoding, width: u8) usize
```

the slot of a difference pair of encoding `how` and `width` among the builder's pairs, a fixed width's its width

### name_of

```mach
pub fun name_of(b: *Builder, s: str) res[mink.base.table.Id[mink.base.intern.Name], Refusal]
```

the id of `s`'s bytes among the object's names, a new name interned, and every name given its label and section slots

### name_bytes

```mach
pub fun name_bytes(b: *Builder, p: *u8, n: usize) res[mink.base.table.Id[mink.base.intern.Name], Refusal]
```

the id of the `n` bytes at `p` among the object's names, as `name_of` makes it

### slotted

```mach
pub fun slotted(b: *Builder, count: usize) bool
```

the label and section slots of every name below `count`, empty for those the builder gave neither, as the object's
names hold names its maker or a finish interned besides the builder's

### label_called

```mach
pub fun label_called(b: *Builder, id: mink.base.table.Id[mink.base.intern.Name]) u32
```

the label named `id`, operand.NO_SYMBOL for a name no label has

### section_titled

```mach
pub fun section_titled(b: *Builder, id: mink.base.table.Id[mink.base.intern.Name]) u32
```

the first section named `id` and not apart, its index plus one, 0 for a name no such section has

### name_at

```mach
pub fun name_at(b: *Builder, id: mink.base.table.Id[mink.base.intern.Name]) View
```

the bytes of the object's name `id`, valid until the next name is interned

### find_name

```mach
pub fun find_name(b: *Builder, p: *u8, n: usize) opt[mink.base.table.Id[mink.base.intern.Name]]
```

the object's name of the `n` bytes at `p`, none when it holds no such name

### mark_of

```mach
pub fun mark_of(b: *Builder, l: Label) opt[*Mark]
```

the state of label `l`, none for operand.NO_SYMBOL or a handle past the builder's labels

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `l` | the label |
| **returns** | a pointer into the builder's labels, valid until the next label is made |

### target

```mach
pub fun target(l: Label, addend: i64) masc.core.operand.Value
```

a symbolic value naming `l` plus `addend`, of the operand's own fixup kind

### names_label

```mach
pub fun names_label(b: *Builder, id: u32) bool
```

whether symbol handle `id` names a label of the builder

### kept_text

```mach
pub fun kept_text(b: *Builder, bytes: *u8, len: usize, nul: bool) res[Span, Refusal]
```

`bytes` copied into the builder's texts, with a nul after them when `nul`, as a span of them

### ordered

```mach
pub fun ordered(b: *Builder, value: u64, width: usize, out: *u8)
```

the low `width` bytes of `value` into `out`, in the set's byte order, as every integer the builder writes is

### offset_at

```mach
pub fun offset_at(area: *Area, at: u32) u64
```

the offset of fragment `at` of `area` in the current pass, its end for its fragment count

### gap

```mach
pub fun gap(al: *Align, offset: u64, length: u64) u64
```

the gap an alignment at `offset` pads, its span `length` bytes long where it states one

### kind_of

```mach
pub fun kind_of(b: *Builder, kind: masc.core.operand.FixupKind) *mink.model.reloc.Kind
```

the relocation kind of fixup kind `kind`, nil when the set binds none

### written_kind

```mach
pub fun written_kind(b: *Builder, kind: masc.core.operand.FixupKind, addend: i64) masc.core.operand.FixupKind
```

the fixup kind fixup kind `kind` is written as for a symbol the instruction states `addend` to, its binding's added
kind under the object's format where the addend is not zero, else itself

### settled

```mach
pub fun settled(area: *Area, x: u32, y: u32) bool
```

whether no instruction the linker may resize lies between fragments `x` and `y` of `area`

### preemptible

```mach
pub fun preemptible(m: *Mark) bool
```

whether other objects may preempt `m`, so only the linker knows where it is

### is_lines

```mach
pub fun is_lines(m: *Mark) bool
```

whether `m` is the line table (`Value.lines`), which no symbol of the object names

### known

```mach
pub fun known(m: *Mark) bool
```

whether a relocation can name `m`: it is placed, has a value, or other objects define it

### through

```mach
pub fun through(b: *Builder, id: u32, addend: i64, exposed: bool) opt[Aimed]
```

the label `id` plus `addend` stands for through its equates, every equate when `exposed` and else those of labels
the object does not hold as symbols, none for a cycle

### home_of

```mach
pub fun home_of(b: *Builder, id: u32) u32
```

the label whose place label `id` names: the label its own definition moved to when `finish` moved it, else itself

### fits

```mach
pub fun fits(v: i64, width: usize) bool
```

whether `v` fits `width` bytes, read as signed or unsigned

