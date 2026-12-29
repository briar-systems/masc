[masc](../README.md) / [disasm](README.md) / **model**

# masc.disasm.model

the state of one disassembly and the records its parts pass between them

Source: [`src/disasm/model.mach`](../../../src/disasm/model.mach)

Uses types from [`masc.asm.core`](../asm/core.md), [`masc.codec.narrow`](../codec/narrow.md), [`masc.core.compress`](../core/compress.md), [`masc.core.field`](../core/field.md), [`masc.core.fill`](../core/fill.md), [`masc.core.inst`](../core/inst.md), [`masc.core.mode`](../core/mode.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.row`](../core/row.md), [`masc.core.set`](../core/set.md), [`masc.core.state`](../core/state.md), [`masc.core.syntax`](../core/syntax.md), [`masc.emit.cfi`](../emit/cfi.md), [`masc.emit.line`](../emit/line.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Label`](#label) | `rec` | a place a label is printed at |
| [`Site`](#site) | `rec` | a relocation at its place |
| [`Mapped`](#mapped) | `rec` | a mapping symbol at its place |
| [`Region`](#region) | `rec` | a region of a section that holds data among its code, which the text states |
| [`Bound`](#bound) | `rec` | a relocation kind and a set-local fixup kind bound to it on the object's architecture |
| [`Aimed`](#aimed) | `rec` | what a relocation refers to, as the text names it |
| [`Step`](#step) | `rec` | one instruction of a statement as decoded |
| [`Scope`](#scope) | `rec` | a selection statements are read back under: the object's, or a combination of the dialect's narrowings of it |
| [`Basis`](#basis) | `rec` | a selection the scopes of a stretch of code narrow: the object's, or one a code mark names, as risc-v's `$xrv64i2p1_c2p0` names the selection the code after it was written under, which the text restates by the dialect's restatement, `.option arch, rv64i2p1_c2p0`, written in the mark's own spelling |
| [`Attempt`](#attempt) | `def` | what a scoped attempt writes |
| [`Named`](#named) | `rec` | the symbols of one name |
| [`Census`](#census) | `rec` | what `census.survey` counted of the object |
| [`Disasm`](#disasm) | `rec` | the state of one disassembly |
| [`Framed`](#framed) | `rec` | a frame of the object at its place |
| [`Located`](#located) | `rec` | a line row at its place, `order` its place among the object's rows, which keeps rows at one offset in their order |
| [`Branch`](#branch) | `rec` | an instruction the assembler writes in a shorter row where its target is in that row's reach, as the object holds it in the longer one |
| [`Probed`](#probed) | `rec` | where a field operand is relocated when it holds a symbol that states no fixup kind |
| [`Restated`](#restated) | `rec` | a section restated by a keyed directive |
| [`Decoded`](#decoded) | `rec` | a stretch of code no label may stand inside, where the code of a section is read for its targets: an instruction, a sequence one statement writes, or an encoding no row decodes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `IN_SECTION` | `str` | `"section"` | the records a refusal is in: the section it was found in, by its index, or the module the format builds from the object, its offset one in the bytes the format writes of the module |
| `IN_MODULE` | `str` | `"module"` |  |
| `PER_LINE` | `usize` | `16` | bytes of raw data on one line |
| `PROBE` | `u32` | `1` | the handle a probe gives the operand it tries |
| `LINE_TABLE` | `u32` | `0xFFFF_FFFF` | the handle the line table is named by, which no symbol or anchor takes |
| `MAX_SCOPES` | `usize` | `64` | the most scopes a disassembly tries, the object's included, and the most of the dialect's narrowings it combines |
| `MAX_COMBINED` | `u32` | `6` |  |
| `STATEMENT` | `Attempt` | `0` |  |
| `REALIGN` | `Attempt` | `1` |  |
| `PAIR` | `Attempt` | `2` |  |
| `IMPLIED_BYTES` | `usize` | `32` | the most bytes and fixups of one instruction `implied_by` compares |
| `IMPLIED_FIXUPS` | `usize` | `8` |  |
| `NONE_STATED` | `u8` | `0` | what a statement may leave to `.reloc`: nothing, the relocations no operand of it takes, or all of them |
| `UNTAKEN_STATED` | `u8` | `1` |  |
| `ALL_STATED` | `u8` | `2` |  |
| `MARKED_TRIED` | `u32` | `4` | the most marked rows a decoded instruction is tried as |
| `RAW_BYTES` | `u64` | `8` | the most bytes an encoding `instructed` states through the raw form takes, the width of an immediate |

## Types

### Label

```mach
pub rec Label {
    section: u32;
    offset:  u64;
    handle:  u32;
}
```

a place a label is printed at

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section's index |
| `offset` | `u64` | the offset within it |
| `handle` | `u32` | the symbol handle the label spells, or for an anchor its number after the stem |

### Site

```mach
pub rec Site {
    section: u32;
    offset:  u64;
    reloc:   u32;
}
```

a relocation at its place

### Mapped

```mach
pub rec Mapped {
    section: u32;
    offset:  u64;
    code:    bool;
    basis:   usize;
    name:    View;
}
```

a mapping symbol at its place

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `bool` | whether it marks where code starts, else where data does |
| `basis` | `usize` | for a code mark, the basis the code after it is read under, by its index among the disassembly's bases |
| `name` | `View` | its symbol's name |

### Region

```mach
pub rec Region {
    section: u32;
    start:   u64;
    end:     u64;
    kind:    *masc.format.dialect.Region;
}
```

a region of a section that holds data among its code, which the text states

| Field | Type | |
| :--- | :--- | :--- |
| `start` | `u64` | where it starts |
| `end` | `u64` | the end of its bytes |
| `kind` | `*masc.format.dialect.Region` | the kind of data |

### Bound

```mach
pub rec Bound {
    kind:    *mink.model.reloc.Kind;
    written: *mink.model.reloc.Kind;
    fixup:   masc.core.operand.FixupKind;
    refines: masc.core.operand.FixupKind;
}
```

a relocation kind and a set-local fixup kind bound to it on the object's architecture

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `*mink.model.reloc.Kind` | the relocation kind an object read holds where the fixup was written: the bound one, or the one the format reads its record back as where it writes the bound one by a record of another kind, as coff writes a branch by IMAGE_REL_AMD64_REL32 and reads that back as a place-relative 32-bit relocation |
| `written` | `*mink.model.reloc.Kind` | the relocation kind it is bound to |
| `fixup` | `masc.core.operand.FixupKind` | the fixup kind |
| `refines` | `masc.core.operand.FixupKind` | the kind a symbol states that the encoder writes as this one, NO_FIXUP for none (`core_fixup.Binding`) |

### Aimed

```mach
pub rec Aimed {
    handle: u32;
    addend: i64;
}
```

what a relocation refers to, as the text names it

### Step

```mach
pub rec Step {
    at:     u64;
    len:    usize;
    ins:    masc.core.inst.Inst;
    values: std.collections.vector.Vector[masc.core.operand.Value];
}
```

one instruction of a statement as decoded

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | its offset in the section |
| `len` | `usize` | its length |
| `values` | `std.collections.vector.Vector[masc.core.operand.Value]` | its operand values, then its list members, grown to what the instruction holds |

### Scope

```mach
pub rec Scope {
    v:     *masc.core.state.Context;
    fills: std.collections.vector.Vector[*masc.core.fill.Pattern];
    mask:  u64;
    kept:  *masc.codec.narrow.Narrowed;
    basis: usize;
    slot:  usize;
}
```

a selection statements are read back under: the object's, or a combination of the dialect's narrowings of it

| Field | Type | |
| :--- | :--- | :--- |
| `v` | `*masc.core.state.Context` | its context |
| `fills` | `std.collections.vector.Vector[*masc.core.fill.Pattern]` | the code fill patterns it admits, longest first |
| `mask` | `u64` | its narrowings, one bit each by the directive's index, none for the object's own selection |
| `kept` | `*masc.codec.narrow.Narrowed` | the narrowed context it owns, nil for the object's |
| `basis` | `usize` | the selection it narrows, by its index among the disassembly's bases |
| `slot` | `usize` | its place among its basis's scopes |

### Basis

```mach
pub rec Basis {
    first:   usize;
    members: std.collections.vector.Vector[usize];
    text:    View;
    kept:    *masc.codec.narrow.Narrowed;
}
```

a selection the scopes of a stretch of code narrow: the object's, or one a code mark names, as risc-v's
`$xrv64i2p1_c2p0` names the selection the code after it was written under, which the text restates by the dialect's
restatement, `.option arch, rv64i2p1_c2p0`, written in the mark's own spelling

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `usize` | its first scope, its own selection unnarrowed |
| `members` | `std.collections.vector.Vector[usize]` | its scopes by their index among the disassembly's, the first first, then those narrowing it that `scopes_of` makes, then those a widening makes the first time the code needs their narrowings |
| `text` | `View` | the spelling the restatement writes, the mark's, empty for a basis no mark names, which the restatement spells by its own selection |
| `kept` | `*masc.codec.narrow.Narrowed` | the context it owns, nil for the object's |

### Attempt

```mach
pub def Attempt: u8
```

what a scoped attempt writes

| Field | Type | |
| :--- | :--- | :--- |
| `STATEMENT` |  | an instruction statement |
| `REALIGN` |  | the alignment a realign marker states |
| `PAIR` |  | a sequence binding the label at its first instruction itself, as `lla`, under `Disasm.here` |

### Named

```mach
pub rec Named {
    head: u32;
    home: u32;
}
```

the symbols of one name

| Field | Type | |
| :--- | :--- | :--- |
| `head` | `u32` | the first of them, as its index plus one |
| `home` | `u32` | the section all its placed symbols lie in as its index plus one, 0 for none placed, `census.SCATTERED` for more than one |

### Census

```mach
pub rec Census {
    first:       std.collections.vector.Vector[bool];
    lone:        std.collections.vector.Vector[*mink.model.group.Rule];
    patched:     std.collections.vector.Vector[bool];
    leader:      std.collections.vector.Vector[u32];
    placed:      std.collections.vector.Vector[u32];
    next_placed: std.collections.vector.Vector[u32];
    next_named:  std.collections.vector.Vector[u32];
    referred:    std.collections.vector.Vector[bool];
    named:       std.collections.map.Map[u32, Named];
    members:     std.collections.map.Map[u32, u32];
}
```

what `census.survey` counted of the object

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `std.collections.vector.Vector[bool]` | per section, whether it is the first of its key among the sections that read back by a name |
| `lone` | `std.collections.vector.Vector[*mink.model.group.Rule]` | per section, the rule of the selection its own symbol leads, nil for a section under none |
| `patched` | `std.collections.vector.Vector[bool]` | per section, whether a relocation is held by it |
| `leader` | `std.collections.vector.Vector[u32]` | per section, the first symbol in the symbol table placed in it that is no section symbol, plus one |
| `placed` | `std.collections.vector.Vector[u32]` | per section, the first symbol placed in it, plus one |
| `next_placed` | `std.collections.vector.Vector[u32]` | per symbol, the next placed in its section, plus one |
| `next_named` | `std.collections.vector.Vector[u32]` | per symbol, the next of its name, plus one |
| `referred` | `std.collections.vector.Vector[bool]` | per symbol, whether a relocation targets it |
| `named` | `std.collections.map.Map[u32, Named]` | the symbols of each name, by the name's index |
| `members` | `std.collections.map.Map[u32, u32]` | how many sections each group holds, by the group's index |

### Disasm

```mach
pub rec Disasm {
    census:     Census;
    heard:      masc.core.relax.Expansion;
    laid:       masc.core.relax.Expansion;
    chosen:     masc.core.relax.Emitted;
    packed:     masc.core.relax.Emitted;
    a:          *std.allocator.Allocator;
    s:          *masc.core.set.Set;
    v:          *masc.core.state.Context;
    syntax:     *masc.core.syntax.Syntax;
    dialect:    *masc.format.dialect.Dialect;
    naming:     *mink.format.contract.Naming;
    cut:        mink.format.contract.Cut;
    modes:      masc.core.mode.State;
    pushed:     masc.core.mode.State;
    o:          *mink.model.object.Object;
    text:       Sink;
    labels:     std.collections.vector.Vector[Label];
    sites:      std.collections.vector.Vector[Site];
    anchors:    std.collections.vector.Vector[Label];
    folded:     std.collections.vector.Vector[u32];
    restated:   std.collections.vector.Vector[Restated];
    sectioned:  std.collections.vector.Vector[bool];
    stands:     std.collections.vector.Vector[u32];
    marking:    std.collections.vector.Vector[u64];
    attributed: std.collections.vector.Vector[u64];
    regions:    std.collections.vector.Vector[Region];
    unnamed:    std.collections.vector.Vector[bool];
    line_table: opt[str];
    object:     View;
    marks:      std.collections.vector.Vector[Mapped];
    marked:     std.collections.vector.Vector[*masc.core.row.Row];
    expansions: masc.core.compress.Expansions;
    refs:       std.collections.vector.Vector[u32];
    branches:   std.collections.vector.Vector[Branch];
    here:       u32;
    mapping:    opt[*mink.format.pair.Mapping];
    mi:         usize;
    headed:     bool;
    stating:    u8;
    stated:     std.collections.vector.Vector[usize];
    traits:     *mink.format.contract.TraitCodec;
    relocs:     res[mink.format.registry.Relocations, mink.base.fail.Fail];
    bound:      std.collections.vector.Vector[Bound];
    fills:      *std.collections.vector.Vector[*masc.core.fill.Pattern];
    scopes:     std.collections.vector.Vector[Scope];
    now:        usize;
    under:      usize;
    bases:      std.collections.vector.Vector[Basis];
    basis:      usize;
    read:       u32;
    bytes:      std.collections.vector.Vector[u8];
    cleared:    std.collections.vector.Vector[u8];
    starts:     std.collections.vector.Vector[usize];
    fixups:     std.collections.vector.Vector[masc.core.field.Fixup];
    symbols:    masc.core.syntax.Symbols;
    count:      u32;
    byte:       opt[str];
    li:         usize;
    ri:         usize;
    apart:      u64;
    forms:      bool;
    named:      [relax.MAX_STEPS]u32;
    names:      u32;
    scratch:    [core_syntax.MAX_ANONYMOUS + 10]u8;
    steps:      [relax.MAX_STEPS]Step;
    stores:     masc.core.syntax.Stores;
    rows:       std.collections.vector.Vector[Located];
    xi:         usize;
    spoken:     masc.emit.line.Spoken;
    frames:     std.collections.vector.Vector[Framed];
    gi:         usize;
    fi:         usize;
    open:       bool;
    si:         usize;
    spelling:   masc.emit.cfi.Spelling;
}
```

the state of one disassembly

| Field | Type | |
| :--- | :--- | :--- |
| `census` | `Census` | what the passes ask of the sections, counted once |
| `heard` | `masc.core.relax.Expansion` | the instructions of the statement being verified, as read back |
| `laid` | `masc.core.relax.Expansion` | the forms the builder would write them in |
| `chosen` | `masc.core.relax.Emitted` | the one of them being laid out |
| `packed` | `masc.core.relax.Emitted` | a shorter or wider form being tried. these four are scratch, reused from one instruction to the next |
| `v` | `*masc.core.state.Context` | the view of the scope being tried |
| `cut` | `mink.format.contract.Cut` | where a linker may cut the object's format's files, which bounds the distances a reassembly resolves |
| `modes` | `masc.core.mode.State` | the assembler modes the text written so far ends under |
| `pushed` | `masc.core.mode.State` | the modes the push of the scope in force saved, which its pop restores |
| `labels` | `std.collections.vector.Vector[Label]` | every label, in place order |
| `sites` | `std.collections.vector.Vector[Site]` | every relocation, in place order |
| `anchors` | `std.collections.vector.Vector[Label]` | the labels the disassembler states, in place order, each numbered after the stem |
| `folded` | `std.collections.vector.Vector[u32]` | per symbol, the weak external whose default definition it is, plus one, 0 for a symbol that is none |
| `restated` | `std.collections.vector.Vector[Restated]` | per section, the keyed directive a coff literal comdat is restated by, none for any other section |
| `sectioned` | `std.collections.vector.Vector[bool]` | per relocation, whether its record names its target's section and not the symbol there (`dialect.Dialect`) |
| `stands` | `std.collections.vector.Vector[u32]` | per symbol, the handle of the label that stands for a restated literal's leader, 0 for any other symbol |
| `marking` | `std.collections.vector.Vector[u64]` | per symbol, the bits of the format's own its text marks it by (`dialect.Marking`), 0 for none |
| `attributed` | `std.collections.vector.Vector[u64]` | per section, the bits of the format's own its text's attributes state (`dialect.Attribute`), 0 for none |
| `regions` | `std.collections.vector.Vector[Region]` | the data regions the text states, in place order |
| `unnamed` | `std.collections.vector.Vector[bool]` | per symbol, whether the text states it by an anchor as it does a nameless one, its own name shared |
| `line_table` | `opt[str]` | the name the text refers to the line table by, none for a format with no line table section |
| `object` | `View` | the object's name its folded defaults are named after, which the text states by `.object`, empty for none |
| `marks` | `std.collections.vector.Vector[Mapped]` | where code and data start, by the object's mapping symbols and its data regions, in place order |
| `marked` | `std.collections.vector.Vector[*masc.core.row.Row]` | the set's rows that take a marker operand, which a decoded instruction a marker relocation lies at is tried as |
| `expansions` | `masc.core.compress.Expansions` | the set's compressions indexed by shorter row, which a compressed instruction is printed by the alias of the row it expands to through |
| `refs` | `std.collections.vector.Vector[u32]` | per handle, less one, how many relocations name it |
| `branches` | `std.collections.vector.Vector[Branch]` | the instructions the assembler may write shorter than the object holds them, in place order |
| `here` | `u32` | the label a PAIR attempt's sequence binds at its first instruction |
| `mapping` | `opt[*mink.format.pair.Mapping]` | the mapping symbols the object may hold, none where the pair of its format states none |
| `mi` | `usize` | the next mapping symbol to read |
| `headed` | `bool` | whether a section's text opens with the directive that enters it, which a module's stream has none of |
| `stating` | `u8` | what the statement being tried may leave to `.reloc`: NONE_STATED, the relocations no operand of it takes (UNTAKEN_STATED), or every relocation (ALL_STATED) |
| `stated` | `std.collections.vector.Vector[usize]` | the relocations, by their index among the sites, the statement that last read back leaves to `.reloc` |
| `traits` | `*mink.format.contract.TraitCodec` | how the object's format holds its traits, which names the sections the text never states |
| `relocs` | `res[mink.format.registry.Relocations, mink.base.fail.Fail]` | the object's format's relocation rows for its architecture, the registry's refusal for a format with none |
| `bound` | `std.collections.vector.Vector[Bound]` | the set's bindings in order of relocation kind |
| `fills` | `*std.collections.vector.Vector[*masc.core.fill.Pattern]` | the code fill patterns of the scope being tried |
| `scopes` | `std.collections.vector.Vector[Scope]` | the object's scope first, then each combination of the narrowings the object's selection is narrowed by |
| `now` | `usize` | the scope in force, which the text written so far ends under |
| `under` | `usize` | the basis the push of the scope in force saved, which its pop puts back |
| `bases` | `std.collections.vector.Vector[Basis]` | the selections scopes narrow, the object's first, then each another code mark names or a statement widens the selection to, once each |
| `basis` | `usize` | the basis of the code being read, as the code mark before it names it or a statement since widened it |
| `read` | `u32` | how many instructions the statement that last read back holds |
| `cleared` | `std.collections.vector.Vector[u8]` | every section's bytes as the builder encodes them, each field its format holds a relocation's addend in cleared, as the format writes the addend there from the relocation |
| `starts` | `std.collections.vector.Vector[usize]` | per section, where its bytes start in `cleared`, empty until they are made |
| `count` | `u32` | how many symbols the object has, the handles past it naming anchors |
| `byte` | `opt[str]` | the one-byte data directive, none for a set whose dialect has none, as spir-v's, whose bytes print only as statements li, ri:   the next label and the next relocation to print |
| `apart` | `u64` | the unique numbers given so far, the last of them the latest |
| `forms` | `bool` | whether instructions are spelled by their rows' own forms |
| `named` | `[relax.MAX_STEPS]u32` | the handles the statement being verified names, which its parse resolves |
| `frames` | `std.collections.vector.Vector[Framed]` | the object's frames in the order the text begins them |
| `gi` | `usize` | the first data region not yet ended |
| `fi` | `usize` | the next frame to begin, the open one before it |
| `open` | `bool` | whether a frame is begun and not yet ended |
| `si` | `usize` | the next rule of the open frame to write |
| `spelling` | `masc.emit.cfi.Spelling` | how the object's format writes a frame to its runtime unwind table |

### Framed

```mach
pub rec Framed {
    section:  u32;
    index:    usize;
    start:    u64;
    end:      u64;
    function: u32;
}
```

a frame of the object at its place

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section of its function |
| `index` | `usize` | its index among the object's frames |
| `start` | `u64` | where it begins in the section |
| `end` | `u64` | where it ends |
| `function` | `u32` | the handle of the label its `.cfi_startproc` follows |

### Located

```mach
pub rec Located {
    section: u32;
    offset:  u64;
    order:   usize;
    loc:     masc.emit.line.Location;
}
```

a line row at its place, `order` its place among the object's rows, which keeps rows at one offset in their order

### Branch

```mach
pub rec Branch {
    section: u32;
    at:      u64;
    len:     u64;
    target:  u64;
    of:      *masc.core.relax.Relaxation;
    short:   u64;
    grows:   bool;
}
```

an instruction the assembler writes in a shorter row where its target is in that row's reach, as the object holds it in
the longer one

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `u32` | the section it is in |
| `at` | `u64` | its offset there |
| `len` | `u64` | its length |
| `target` | `u64` | the place its relative operand names |
| `of` | `*masc.core.relax.Relaxation` | the relaxation that grows the shorter row into it |
| `short` | `u64` | the shorter instruction's length |
| `grows` | `bool` | whether the assembler grows it to its length by itself, laying the section's branches out from their shortest |

### Probed

```mach
pub rec Probed {
    offset: usize;
    kind:   masc.core.operand.FixupKind;
}
```

where a field operand is relocated when it holds a symbol that states no fixup kind

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `usize` | the field's offset from the instruction's start |
| `kind` | `masc.core.operand.FixupKind` | the fixup kind the encoder gives the symbol there, as x86's pc-relative kind for a rip-relative address |

### Restated

```mach
pub rec Restated {
    keyed:   *masc.asm.core.Keyed;
    entsize: u64;
}
```

a section restated by a keyed directive

| Field | Type | |
| :--- | :--- | :--- |
| `keyed` | `*masc.asm.core.Keyed` | the directive, `.strings` or `.constants` (`core.KEYED`), nil for a section stated as it is |
| `entsize` | `u64` | its element size |

### Decoded

```mach
pub rec Decoded {
    at:  u64;
    len: u64;
}
```

a stretch of code no label may stand inside, where the code of a section is read for its targets: an instruction, a
sequence one statement writes, or an encoding no row decodes

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where it starts in the section |
| `len` | `u64` | its length |

