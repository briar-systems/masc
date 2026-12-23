[masc](../README.md) / [core](README.md) / **register**

# masc.core.register

the register model every instruction set fills in

a register file is static rows: classes, registers and one debug number
column per format. the parser, the printer, the encoder, the cfi writer and
mirl's allocator all read these rows, so no register fact lives anywhere
else. reserved and allocatable sets are calling-convention facts and are not
modelled here.

a register row states what a selection and the state code runs under must
hold for it to exist, over extensions and state values, as x86's r8 needs
64-bit width and risc-v's x16 to x31 need the i base. a context filters the
file through these conditions once (`masc.core.state.select`), and every
query after that reads its view.

registers of one bank share its storage, each a footprint within it. a
register whose physical storage is chosen at run time, as x87 st(i) relative
to the stack top, a slice of a tile its index register names, or a register of
a renaming window, states the places it may be, and is exactly one of them.
two rows overlap when some place of each shares storage, and one lies within
another only at every place of each, so a may-alias pair overlaps, neither
contains the other and no write of one provably kills the other.

a write through a register leaves the rest of its bank as far as its row's
reach names it, the whole bank past its footprint or a stated part of it, as
an mmx write sets only the exponent of its own x87 register. it keeps, clears
or sets that rest as its row states, unless the write's encoding decides it,
as x86 vex does for a vector register. `overwrites` derives what a write
overwrites from those facts and the footprints, so a reader ending the values
a write kills asks it alone.

a register of a tuple class is a tuple of other rows, its members, and holds
no storage of its own: its storage is theirs, laid end to end in its class's
order, so each member is a view of it as al is of rax. overlap, within,
overwrites and the overlap index read a tuple through its members, so a
reader that follows storage gets each member of a tuple for free. a pair is
a tuple of two, as risc-v amocas.q's even pair, aarch64 casp's or x86
cmpxchg16b's rdx:rax, and a group of n, as a risc-v vector group at lmul n
or a segment of its fields, is a tuple of n. an allocator takes one virtual
of a tuple class and reads each member through `member`.

Source: [`src/core/register.mach`](../../../src/core/register.mach)

Uses types from [`masc.core.index`](index.md), [`masc.core.quantity`](quantity.md), [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Id`](#id) | `def` | a register's identity: its class index plus one in the high half and its hardware number in the low half, so 0 names no register |
| [`Kind`](#kind) | `def` | the kind of storage a class names |
| [`Order`](#order) | `def` | how the members of a tuple make up its value |
| [`Class`](#class) | `rec` | a class of registers an operand can name |
| [`Flags`](#flags) | `def` | fixed architectural roles, as bits of a register's flags |
| [`Extend`](#extend) | `def` | what a write through a register leaves in the rest of its bank, the storage past its own footprint that other registers of the bank hold, as far as the row's reach names it, the rest past the reach always kept |
| [`Places`](#places) | `rec` | the places a register may be, one of which it is at any moment and none of which a static fact can choose, as x87 st(i) is one of the eight physical registers by the stack top, a tile slice is one of its tile's by the index register naming it, or a windowed register is one of each window's by the current window |
| [`Part`](#part) | `rec` | a part of a bank stated relative to a register's place, which moves with the place |
| [`Reach`](#reach) | `tag` | the part of its bank past its footprint a write's extension reaches, what an extension other than KEEP clears or sets |
| [`Rows`](#rows) | `rec` | rows of a register file as a pointer to static row indices and a count |
| [`Register`](#register) | `rec` | one register |
| [`Alias`](#alias) | `rec` | a further spelling of a register the parser accepts |
| [`Format`](#format) | `def` | a debug format that numbers registers |
| [`Column`](#column) | `rec` | one debug format's numbers, parallel to the file's registers, under the state its flavour names, as the i386 psABI numbers the registers of 32-bit code otherwise than the x86-64 psABI those of 64-bit code |
| [`File`](#file) | `rec` | a register file: its quantities and the slots that bind them, classes, registers, aliases and debug columns |
| [`Dense`](#dense) | `rec` | the numbers one class of a file spans, an entry of the file's index of rows by identity |
| [`Available`](#available) | `rec` | a context's view of a register file: the rows it admits, the quantity each slot binds and the range each quantity resolves to, which `masc.core.state.select` makes |
| [`Unavailable`](#unavailable) | `rec` | a register named that the context does not admit |
| [`Absent`](#absent) | `tag` | why a view refused a register |
| [`Span`](#span) | `rec` | a run of the rows an `Overlaps` holds, `rows.data[first]` up to `first + count` |
| [`Overlaps`](#overlaps) | `rec` | the rows of a register file each row shares storage with, as `overlap` decides, the row itself first |
| [`Placement`](#placement) | `rec` | where the pieces of a part lie in the storage of a container, each amount a fixed part plus a part per unit of the multiplier of one slot, so a part whose placement varies linearly with that multiplier has one placement, as risc-v's v1 lies one vlen into the group v0:v1 whatever vlen is |
| [`Lying`](#lying) | `rec` | a row lying within another, an entry of a file's lying lists |
| [`Lyings`](#lyings) | `rec` | one row's lying list as a pointer to static entries and a count |
| [`View`](#view) | `rec` | a class viewed within another, as a 32-bit class in the low half of a 64-bit class or a 64-bit float class in the low part of a vector class |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the identity of hardware number `number` in class `class` |
| [`class_of`](#class_of) | the class index of `reg`, which names a register |
| [`number_of`](#number_of) | the hardware number of `reg` within its class |
| [`id_of`](#id_of) | the identity of a register row |
| [`named`](#named) | the register spelled `name` in `file`, by its name or one of its aliases, whatever the selection |
| [`row_named`](#row_named) | the row of `file` of the register spelled `name`, the lookup `named` reads |
| [`index_of`](#index_of) | the row index of `reg` in `file`, by the file's index of rows by identity |
| [`first_alias`](#first_alias) | the first alias of the register `reg` of `file`, none when it has none |
| [`bit`](#bit) | whether the bit of `reg`'s row is set in `words`, a bit set laid out over the rows of `file`, 64 rows to a word and `len` words long |
| [`row_of`](#row_of) | the row of `reg` in `file` |
| [`tuple`](#tuple) | whether `row` is a tuple of other rows, holding no storage of its own |
| [`member`](#member) | member `k` of the tuple `reg` of `file` in its class's order, none when reg is no tuple of the file or has no member k |
| [`tuple_of`](#tuple_of) | the tuple of class `class` of `file` whose first member is `first`, none where no tuple of the class starts there, as no risc-v pair starts at an odd x register |
| [`tuple_class`](#tuple_class) | the class of `file` an operand may admit whose members are tuples of `arity` registers starting in class `of` at a step of `step` in order `order`, none when the file has none, as the risc-v pairs of x registers at 2 by significance, an lmul 4 vector group at 4 or a segment of 4 fields at emul 1 at 1 apart, and aarch64 casp's x pairs by address beside msrr's by significance |
| [`class_row`](#class_row) | the class row of `reg` in `file` |
| [`class_named`](#class_named) | the index of the class of `file` named `name` |
| [`class_viewed`](#class_viewed) | the index of the class of `file` named `name`, a view of text |
| [`first_column`](#first_column) | the first column of `file` for `format`, by binary search of the columns, which a file keeps in ascending order of format, `file.column_count` when it has none |
| [`numbered_in`](#numbered_in) | the number column `col` gives row `row`, none when it leaves the register unnumbered |
| [`numbered_by`](#numbered_by) | the register of `file` column `col` gives `number`, none when no register has it |
| [`init`](#init) | a view of `file` admitting no row, every slot unbound and every quantity across its domain, which the context it is made for fills in |
| [`admit`](#admit) | row `row` of the file admitted by the view, which only the context making it sets |
| [`dnit`](#dnit) | release a view's storage |
| [`admitted`](#admitted) | the register `reg` through the view |
| [`lookup`](#lookup) | the register spelled exactly `name` through the view, by its name or one of its aliases |
| [`bound`](#bound) | the quantity slot `slot` binds through the view, none when no binding of it holds or the file has no such slot |
| [`range`](#range) | the multipliers quantity `q` of the file resolves to through the view, the one multiplier 1 for a quantity the file has not or a view of no file |
| [`multiplier`](#multiplier) | the multiplier the slot `slot` resolves to through the view: its bound quantity's when the context fixes it, none when the context leaves a choice to the implementation, binds no quantity or the file has no such slot |
| [`members`](#members) | the most members the class `class` of `file` has through the view: its count at the largest multiplier its slot's quantity resolves to, or at the slot's largest legal multiplier when no binding of it holds |
| [`held_members`](#held_members) | the members of class `class` the view holds, counted to the highest numbered one it admits: a register of a higher number than its extension admits, as x86's xmm16 to xmm31 below avx-512, is not held, though the class counts it |
| [`width`](#width) | the bits of each member of the class of `reg` through the view |
| [`scale_of`](#scale_of) | the scale a row's footprint varies with, none when it is fixed: its class width, pieces, places and reach take one, and a tuple's class width the one its members take |
| [`slot_next`](#slot_next) | the least legal multiplier of slot `slot` past `m` among the quantities it may bind, 0 when none is, as no multiplier is 0 |
| [`slot_most`](#slot_most) | the largest legal multiplier of slot `slot`, 1 for a fixed footprint or a slot binding nothing |
| [`width_most`](#width_most) | the most bits a member of class `class` of `file` holds at any legal multiplier of its width's slot |
| [`count_most`](#count_most) | the most members class `class` of `file` has at any legal multiplier of its count's slot |
| [`overlap`](#overlap) | whether rows `a` and `b` of `file` share storage at some legal multiplier of each scale and some place of each, which is what an allocator must assume when the scale or the place is unknown |
| [`overlaps_of`](#overlaps_of) | the overlap index of `file`, its rows indexed by bank and no row's list built, which `overlaps_dnit` gives back |
| [`overlapping`](#overlapping) | the rows row `row` of `o`'s file shares storage with, itself first, built and kept when first asked |
| [`overlaps_dnit`](#overlaps_dnit) | everything `o` holds given back |
| [`lies`](#lies) | where row `part` of `file` lies within row `whole` at every legal multiplier, one placement whose amounts each vary linearly with the multiplier, none where it lies within at none or its placements follow no one line |
| [`resolve`](#resolve) | placement `p` at multiplier `m` of its slot, every amount fixed |
| [`same_placement`](#same_placement) | whether placements `a` and `b` are one at every multiplier |
| [`lying_in`](#lying_in) | the rows of `file` lying within row `row`, each with its placement, in row order |
| [`view_of`](#view_of) | class `part` of `file` as a view within class `whole`, none when the pair is no view |
| [`within`](#within) | where row `part` of `file` lies within row `container` when every scale has multiplier `multiplier` |
| [`extend_of`](#extend_of) | what a write through row `row` leaves in the part of its bank the row's reach names: `stated`, where the write's encoding decides it, as a vex write of xmm0 zeroing the rest of ymm0 a legacy sse write keeps, the row's else |
| [`overwrites`](#overwrites) | whether a write through row `written` of `file` leaves every bit of row `other` overwritten, at every legal multiplier of each scale and every place of each: other lies within written's footprint, with the part of the bank written's reach names where the write, its extension `stated` where its encoding decides one as `extend_of` finds it, zeroes or sets it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `Id` | `0` |  |
| `GENERAL` | `Kind` | `0` |  |
| `FLOAT` | `Kind` | `1` |  |
| `VECTOR` | `Kind` | `2` |  |
| `PREDICATE` | `Kind` | `3` |  |
| `FLAGS` | `Kind` | `4` |  |
| `TILE` | `Kind` | `5` |  |
| `SYSTEM` | `Kind` | `6` |  |
| `UNSTATED_ORDER` | `Order` | `0` |  |
| `SIGNIFICANCE` | `Order` | `1` |  |
| `ADDRESS` | `Order` | `2` |  |
| `APART` | `Order` | `3` |  |
| `STACK` | `Flags` | `0x1` |  |
| `ZERO` | `Flags` | `0x2` |  |
| `PC` | `Flags` | `0x4` |  |
| `ACCRUED` | `Flags` | `0x8` |  |
| `LENGTH` | `Flags` | `0x10` |  |
| `UNSPELLED` | `Flags` | `0x20` |  |
| `LINK` | `Flags` | `0x40` |  |
| `UNSTATED` | `Extend` | `0` |  |
| `KEEP` | `Extend` | `1` |  |
| `ZEROES` | `Extend` | `2` |  |
| `ONES` | `Extend` | `3` |  |
| `ONE_PLACE` | `Places` | `Places{...}` |  |
| `NO_ROWS` | `Rows` | `Rows{...}` |  |
| `DWARF` | `Format` | `0` |  |
| `CODEVIEW` | `Format` | `1` |  |
| `UNNUMBERED` | `u32` | `0xFFFF_FFFF` | the number a column holds for a register the format does not number |
| `PAGE` | `u32` | `32` | the numbers per page of a file's index of rows by identity |
| `NO_PLACEMENT` | `Placement` | `Placement{...}` |  |
| `NO_LYINGS` | `Lyings` | `Lyings{...}` |  |
| `NO_ROW` | `u32` | `0xFFFF_FFFF` | the row a view entry names when its pair of classes is no view |
| `NO_VIEW` | `View` | `View{...}` |  |

## Types

### Id

```mach
pub def Id: u32
```

a register's identity: its class index plus one in the high half and its
hardware number in the low half, so 0 names no register

### Kind

```mach
pub def Kind: u8
```

the kind of storage a class names

### Order

```mach
pub def Order: u8
```

how the members of a tuple make up its value

| Field | Type | |
| :--- | :--- | :--- |
| `UNSTATED_ORDER` |  | no order, the value of a class of single registers, which check refuses of a tuple class |
| `SIGNIFICANCE` |  | one value its first member holds the least significant bits of and each next member the bits above, whatever the byte order, as risc-v amocas.q's even register holds the low half (src/unpriv/zacas.adoc) and x86 rax the low half of rdx:rax. memory holds the value in the byte order, so the first member lies at the lowest address little-endian and at the highest big-endian |
| `ADDRESS` |  | one value its first member is loaded from and stored to the lowest address of and each next member the address above, so which member is least significant follows the byte order, as aarch64 casp's \<Xs> is the low half little-endian and the high half big-endian (DDI 0487, CASP: "if BigEndian then s1:s2 else s2:s1") |
| `APART` |  | no one value, each member holding its own, as an aarch64 ld4 list or an sve tuple |

### Class

```mach
pub rec Class {
    name:  str;
    kind:  Kind;
    width: masc.core.quantity.Scaled;
    count: masc.core.quantity.Scaled;
    arity: u8;
    order: Order;
    fixed: bool;
    step:  u8;
}
```

a class of registers an operand can name

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, unique within the file and stable: a saved text names the class by it, so it never depends on the class's place |
| `kind` | `Kind` | what its members hold |
| `width` | `masc.core.quantity.Scaled` | the bits of each member, or of one row of a tile. a tuple's are its members' bits together |
| `count` | `masc.core.quantity.Scaled` | the hardware numbers its encoding spans, 0 to count - 1, which may scale with the slot of its width, as the slices of an sme tile number svl / esize. a member past the count a context resolves does not exist there |
| `arity` | `u8` | the registers each member is a tuple of, 0 for a class of single registers. a tuple is numbered by its first member's number, so an aligned pair is encoded as its first register is, and is spelled by its members |
| `order` | `Order` | how a tuple's members make up its value, UNSTATED_ORDER for a class of single registers |
| `fixed` | `bool` | whether its members are fixed tuples an instruction names without an operand, as x86 cmpxchg16b's rdx:rax and rcx:rbx, so no operand admits the class and an allocator never chooses one. false for a class of single registers |
| `step` | `u8` | the alignment of a chosen tuple class: each tuple's first member is numbered a multiple of it, but a tuple of the zero register `arity` times, numbered as that register wherever it is, as aarch64 sysp's xzr, xzr at 31. a risc-v pair's is 2, an lmul 4 vector group's 4, and a segment of 3 fields at emul 2 is 6 registers at a step of 2. 0 for a class of single registers or of fixed tuples |

### Flags

```mach
pub def Flags: u8
```

fixed architectural roles, as bits of a register's flags

| Field | Type | |
| :--- | :--- | :--- |
| `STACK` |  | the stack pointer |
| `ZERO` |  | a register that reads zero and discards what is written to it |
| `PC` |  | the program counter |
| `ACCRUED` |  | a register an instruction adds to rather than replaces, as risc-v fflags and vxsat, so an implicit write of it keeps what it held and is a read as well. an operand naming it, as aarch64's msr fpsr, replaces it whole |
| `LENGTH` |  | the count of elements a vector instruction acts on, as risc-v vl. an instruction that reads it writes a vector register only up to it and may keep the elements past it, so it reads every vector register it writes, but where a role rule narrows the role under a state that keeps none of them (`effect.RoleRule`) |
| `UNSPELLED` |  | state no syntax spells, as x86's flag bits, segment bases and task register, which only effects and debug formats name. the name index holds no entry for it, so the parser reads its name as unknown |
| `LINK` |  | the register a call leaves the return address in, as risc-v ra and aarch64 x30, whose dwarf number is the architecture's return address column. a set whose calls leave it in memory, as x86, flags none, and its return address column numbers no register |

### Extend

```mach
pub def Extend: u8
```

what a write through a register leaves in the rest of its bank, the storage past its own footprint that other
registers of the bank hold, as far as the row's reach names it, the rest past the reach always kept. a reach holding
nothing another register holds leaves nothing to extend into, so only KEEP is stated there. every row states one and
check refuses UNSTATED, so a row that forgets its fact never reads as keeping

| Field | Type | |
| :--- | :--- | :--- |
| `UNSTATED` |  | no fact, the value of a row that states none |
| `KEEP` |  | the rest keeps its value, as x86 ax, al and ah within rax, a legacy sse write of xmm0 within ymm0, or a risc-v csr field within the csr that holds it |
| `ZEROES` |  | the rest is cleared, as x86 eax within rax, aarch64 w0 within x0, or a vex write of xmm0 up to the widest vector register |
| `ONES` |  | the rest is set, as a narrower float nan-boxed within a wider float register, or an mmx write of the exponent of the x87 register it shares, the part of the bank its row's reach names |

### Places

```mach
pub rec Places {
    count: masc.core.quantity.Scaled;
    step:  masc.core.quantity.Scaled;
}
```

the places a register may be, one of which it is at any moment and none of which a static fact can choose, as x87
st(i) is one of the eight physical registers by the stack top, a tile slice is one of its tile's by the index register
naming it, or a windowed register is one of each window's by the current window. the places are a set, so a window
that wraps around its bank states its first place at the lowest offset

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `masc.core.quantity.Scaled` | how many places, 1 for a register at one place. at least 1 at every multiplier |
| `step` | `masc.core.quantity.Scaled` | the bits from the start of one place to the next, so place k's pieces start at the row's offset plus k times step. never 0 where count exceeds 1, which would state one place twice |

### Part

```mach
pub rec Part {
    offset: masc.core.quantity.Scaled;
    stride: masc.core.quantity.Scaled;
    count:  masc.core.quantity.Scaled;
    width:  masc.core.quantity.Scaled;
}
```

a part of a bank stated relative to a register's place, which moves with the place

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `masc.core.quantity.Scaled` | the bit of the part's first piece past the start of the register's first piece at its place |
| `stride` | `masc.core.quantity.Scaled` | the bits from the start of one piece to the next |
| `count` | `masc.core.quantity.Scaled` | the pieces |
| `width` | `masc.core.quantity.Scaled` | the bits of each piece |

### Reach

```mach
pub tag Reach: u8 {
    bank;
    part: Part;
}
```

the part of its bank past its footprint a write's extension reaches, what an extension other than KEEP clears or sets

| Case | Payload | |
| :--- | :--- | :--- |
| `bank` |  | the whole bank past the footprint, as eax within rax or xmm0 within zmm0 |
| `part` | `Part` | the part only, the rest of the bank kept, as an mmx write sets bits 64 to 79 of its own x87 register (Intel SDM Vol. 1 9.6.2) and keeps the others. it holds storage at every multiplier and lies clear of the register's own |

### Rows

```mach
pub rec Rows {
    at:  *u32;
    len: u32;
}
```

rows of a register file as a pointer to static row indices and a count

### Register

```mach
pub rec Register {
    name:     str;
    class:    u16;
    number:   u16;
    bank:     u16;
    offset:   masc.core.quantity.Scaled;
    stride:   masc.core.quantity.Scaled;
    count:    masc.core.quantity.Scaled;
    places:   Places;
    flags:    Flags;
    requires: masc.core.requirement.Requirement;
    extend:   Extend;
    reach:    Reach;
    members:  Rows;
}
```

one register

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the spelling the printer writes |
| `class` | `u16` | the index of its class in the file |
| `number` | `u16` | its hardware number within the class |
| `bank` | `u16` | the storage it shares with every register of the same bank |
| `offset` | `masc.core.quantity.Scaled` | the bit within the bank where its first piece starts, at its first place |
| `stride` | `masc.core.quantity.Scaled` | the bits from the start of one of its pieces to the next |
| `count` | `masc.core.quantity.Scaled` | its pieces, each its class's width, so a contiguous register has 1 |
| `places` | `Places` | the places it may be, ONE_PLACE for a register whose storage no run-time state chooses |
| `flags` | `Flags` | its fixed architectural roles |
| `requires` | `masc.core.requirement.Requirement` | what a selection and its state must hold for it to exist, over extensions and state values, none for every one |
| `extend` | `Extend` | what a write through it leaves in the part of its bank `reach` names, unless the write states otherwise. never UNSTATED |
| `reach` | `Reach` | the part of its bank past its footprint a write's extension reaches |
| `members` | `Rows` | the rows a tuple is of, as many as its class's arity, in its class's order, NO_ROWS for a register of storage of its own. a tuple's own bank, offset, stride, pieces, places, extend and reach state nothing: it has no pieces and no extension, and a write through it is a write through each member as that member's row states. only a register reading zero is a member twice, as risc-v amocas's pair named x0 is x0 twice, both halves reading zero and a write of either discarded (src/unpriv/zacas.adoc) |

### Alias

```mach
pub rec Alias {
    name:     str;
    register: u32;
}
```

a further spelling of a register the parser accepts

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the spelling |
| `register` | `u32` | the index of the register it names in the file's rows  a file lists its aliases in ascending order of register, and the first alias of a register is the one a syntax that writes aliases prefers |

### Format

```mach
pub def Format: u8
```

a debug format that numbers registers

### Column

```mach
pub rec Column {
    format:   Format;
    flavour:  masc.core.requirement.Requirement;
    numbers:  *u32;
    len:      u32;
    numbered: masc.core.index.Numbers;
}
```

one debug format's numbers, parallel to the file's registers, under the state its flavour names, as the i386 psABI
numbers the registers of 32-bit code otherwise than the x86-64 psABI those of 64-bit code

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `Format` | the format |
| `flavour` | `masc.core.requirement.Requirement` | what a context must hold to read this column, requirement.NO_ALTERNATIVES for one every context reads. no context holds the flavours of two columns of one format |
| `numbers` | `*u32` | one number per register row |
| `len` | `u32` | how many numbers there are, the file's register count |
| `numbered` | `masc.core.index.Numbers` | the registers it numbers, by number, one entry per numbered register |

### File

```mach
pub rec File {
    quantities:     masc.core.quantity.Quantities;
    bindings:       masc.core.quantity.Bindings;
    slot_count:     u32;
    classes:        *Class;
    class_count:    u32;
    class_names:    masc.core.index.Index;
    registers:      *Register;
    register_count: u32;
    aliases:        *Alias;
    alias_count:    u32;
    names:          masc.core.index.Index;
    columns:        *Column;
    column_count:   u32;
    lying:          *Lying;
    lying_first:    *u32;
    views:          *View;
    dense:          *Dense;
    dense_pages:    *u32;
    dense_rows:     *u32;
}
```

a register file: its quantities and the slots that bind them, classes, registers, aliases and debug columns

| Field | Type | |
| :--- | :--- | :--- |
| `quantities` | `masc.core.quantity.Quantities` | the quantities its widths and footprints scale with |
| `bindings` | `masc.core.quantity.Bindings` | which quantity each slot binds under which requirement, every slot below slot_count bound by one at least |
| `slot_count` | `u32` | how many slots a scaled amount may name |
| `class_names` | `masc.core.index.Index` | the classes by name, one entry per class |
| `registers` | `*Register` | the register rows in ascending order of identity |
| `names` | `masc.core.index.Index` | the registers by spelling, one entry per register row and per alias. an entry's row is the register's own row, or the register count plus the alias's index |
| `columns` | `*Column` | the debug columns in ascending order of format, one per format and flavour |
| `lying` | `*Lying` | the rows lying within each row, every row's list laid end to end in row order: row w's list is lying[lying_first[w] .. lying_first[w + 1]], each row p other than w that `lies` within w, in row order. nil for a file with no rows |
| `lying_first` | `*u32` | register_count + 1 offsets into lying, nil where lying is |
| `views` | `*View` | the view of each pair of classes, class_count * class_count entries, the pair (part, whole) at part * class_count + whole. nil for a file with no classes |
| `dense` | `*Dense` | the rows by identity, one entry per class, laid out in pages of PAGE numbers: class k's numbers run from dense[k].base, a multiple of PAGE, for dense[k].len numbers, and the page of number n is dense_pages[dense[k].first + (n - base) / PAGE], the offset in dense_rows of PAGE rows, each a row or NO_ROW. a page with no register is the first PAGE entries of dense_rows, which are all NO_ROW. nil for a file with no classes |
| `dense_pages` | `*u32` | the page offsets of every class, class after class |
| `dense_rows` | `*u32` | the pages, the empty one first |

### Dense

```mach
pub rec Dense {
    base:  u32;
    len:   u32;
    first: u32;
}
```

the numbers one class of a file spans, an entry of the file's index of rows by identity

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `u32` | the first number of the class's first page, the least number of a register of the class rounded down to a page |
| `len` | `u32` | how many numbers lie from base to the end of the page of the greatest, zero for a class with no registers |
| `first` | `u32` | where the class's pages start in the file's dense pages |

### Available

```mach
pub rec Available {
    file:      *File;
    allocator: *std.allocator.Allocator;
    rows:      std.collections.bitset.Bitset;
    bound:     *u8;
    ranges:    *masc.core.quantity.Range;
    held:      *u32;
}
```

a context's view of a register file: the rows it admits, the quantity each slot binds and the range each quantity
resolves to, which `masc.core.state.select` makes

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `*File` | the file, nil for a set with none, whose view then holds nothing |
| `allocator` | `*std.allocator.Allocator` | the allocator the view's storage came from |
| `rows` | `std.collections.bitset.Bitset` | one bit per register row, set when the context admits it |
| `bound` | `*u8` | per slot, the index of the quantity it binds, quantity.UNBOUND when no binding holds |
| `ranges` | `*masc.core.quantity.Range` | per quantity, the multipliers every bound that holds leaves, never empty |
| `held` | `*u32` | per class, one past the highest number of a row of it the view admits, 0 for none |

### Unavailable

```mach
pub rec Unavailable {
    row:      *Register;
    requires: masc.core.requirement.Requirement;
}
```

a register named that the context does not admit

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*Register` | its row |
| `requires` | `masc.core.requirement.Requirement` | its requirement, which the context leaves unmet or whose class does not number it under the context, rendered by `masc.core.unmet.spell_unmet` |

### Absent

```mach
pub tag Absent: u8 {
    unknown;
    unavailable: Unavailable;
}
```

why a view refused a register

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` |  | no row of the file is it or spells it |
| `unavailable` | `Unavailable` | its row's condition is unmet by the context |

### Span

```mach
pub rec Span {
    first: u32;
    count: u32;
}
```

a run of the rows an `Overlaps` holds, `rows.data[first]` up to `first + count`

### Overlaps

```mach
pub rec Overlaps {
    file:   *File;
    banked: std.collections.vector.Vector[u32];
    banks:  std.collections.vector.Vector[u32];
    first:  std.collections.vector.Vector[u32];
    count:  std.collections.vector.Vector[u32];
    rows:   std.collections.vector.Vector[u32];
}
```

the rows of a register file each row shares storage with, as `overlap` decides, the row itself first. rows of a bank
are indexed once, and a row's own list is built the first time it is asked, so a reader pays only for the rows it
touches, as a walk over code naming a few general registers of a file holding hundreds of tile slices. a tuple is
indexed under the bank of each of its members, so a member's list holds every tuple it is in and a tuple's every row
its members share storage with

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `*File` | the file |
| `banked` | `std.collections.vector.Vector[u32]` | the rows by bank, ascending bank and within one ascending row, a tuple once under each of its members' banks |
| `banks` | `std.collections.vector.Vector[u32]` | where each bank's rows start in `banked`, by bank, and one past them where the last ends |
| `first` | `std.collections.vector.Vector[u32]` | where each row's overlapping rows start in `rows`, by row, NOT_BUILT before it is asked |
| `count` | `std.collections.vector.Vector[u32]` | how many there are, by row |
| `rows` | `std.collections.vector.Vector[u32]` | the lists built |

### Placement

```mach
pub rec Placement {
    offset: masc.core.quantity.Scaled;
    width:  masc.core.quantity.Scaled;
    stride: masc.core.quantity.Scaled;
    count:  masc.core.quantity.Scaled;
}
```

where the pieces of a part lie in the storage of a container, each amount a fixed part plus a part per unit of the
multiplier of one slot, so a part whose placement varies linearly with that multiplier has one placement, as risc-v's
v1 lies one vlen into the group v0:v1 whatever vlen is. a fixed placement is the case of no per part. an amount may
be any share of the container's, a fraction of one register as well as a multiple of it, since the multiplier scales
the bits and never the register: a part of half a vector register states half the register's per part

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `masc.core.quantity.Scaled` | the bit of the part's first piece, counted from the container's first piece |
| `width` | `masc.core.quantity.Scaled` | the bits of each piece |
| `stride` | `masc.core.quantity.Scaled` | the bits from the start of one piece to the next |
| `count` | `masc.core.quantity.Scaled` | the pieces, so piece i lies at offset + i * stride  every amount with a per part names one slot. `resolve` gives the placement at one multiplier of it, and two placements are one when `same_placement` holds, at every multiplier, or when it holds of each resolved at one |

### Lying

```mach
pub rec Lying {
    row:       u32;
    placement: Placement;
}
```

a row lying within another, an entry of a file's lying lists

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row lying within |
| `placement` | `Placement` | where it lies, the one placement `lies` gives |

### Lyings

```mach
pub rec Lyings {
    at:  *Lying;
    len: u32;
}
```

one row's lying list as a pointer to static entries and a count

### View

```mach
pub rec View {
    placement: Placement;
    part:      u32;
    whole:     u32;
}
```

a class viewed within another, as a 32-bit class in the low half of a 64-bit class or a 64-bit float class in the low
part of a vector class. a pair of classes is a view when they differ, every row of the part class lies within exactly
one row of the whole class at one placement shared by every row of the part class, and every row of the whole class
holds exactly one row of the part class

| Field | Type | |
| :--- | :--- | :--- |
| `placement` | `Placement` | the placement every row of the part class lies within its row of the whole class at |
| `part` | `u32` | the first row of the part class, NO_ROW when the pair is no view |
| `whole` | `u32` | the row of the whole class `part` lies within |

## Functions

### make

```mach
pub fun make(class: u16, number: u16) Id
```

the identity of hardware number `number` in class `class`

### class_of

```mach
pub fun class_of(reg: Id) u16
```

the class index of `reg`, which names a register

### number_of

```mach
pub fun number_of(reg: Id) u16
```

the hardware number of `reg` within its class

### id_of

```mach
pub fun id_of(row: *Register) Id
```

the identity of a register row

### named

```mach
pub fun named(file: *File, name: std.types.view.View, fold: bool) opt[Id]
```

the register spelled `name` in `file`, by its name or one of its aliases, whatever the selection. a `fold` reads the capitals of `name`
as lower case, so it finds only a name or alias its set's rows spell in lower case

### row_named

```mach
pub fun row_named(file: *File, name: std.types.view.View, fold: bool) opt[u32]
```

the row of `file` of the register spelled `name`, the lookup `named` reads

### index_of

```mach
pub fun index_of(file: *File, reg: Id) opt[u32]
```

the row index of `reg` in `file`, by the file's index of rows by identity

### first_alias

```mach
pub fun first_alias(file: *File, reg: Id) opt[*Alias]
```

the first alias of the register `reg` of `file`, none when it has none

### bit

```mach
pub fun bit(file: *File, words: *u64, len: u32, reg: Id) bool
```

whether the bit of `reg`'s row is set in `words`, a bit set laid out over the rows of `file`, 64 rows to a word and `len` words long

### row_of

```mach
pub fun row_of(file: *File, reg: Id) opt[*Register]
```

the row of `reg` in `file`

### tuple

```mach
pub fun tuple(row: *Register) bool
```

whether `row` is a tuple of other rows, holding no storage of its own

### member

```mach
pub fun member(file: *File, reg: Id, k: u32) opt[Id]
```

member `k` of the tuple `reg` of `file` in its class's order, none when reg is no tuple of the file or has no member k

### tuple_of

```mach
pub fun tuple_of(file: *File, class: u16, first: Id) opt[Id]
```

the tuple of class `class` of `file` whose first member is `first`, none where no tuple of the class starts there, as
no risc-v pair starts at an odd x register. a tuple is numbered by its first member's number, so this is the one row
it can be

### tuple_class

```mach
pub fun tuple_class(file: *File, of: u16, arity: u8, step: u8, order: Order) opt[u16]
```

the class of `file` an operand may admit whose members are tuples of `arity` registers starting in class `of` at a
step of `step` in order `order`, none when the file has none, as the risc-v pairs of x registers at 2 by
significance, an lmul 4 vector group at 4 or a segment of 4 fields at emul 1 at 1 apart, and aarch64 casp's x pairs
by address beside msrr's by significance. check holds a file to one class of each, and a fixed class is no operand's

### class_row

```mach
pub fun class_row(file: *File, reg: Id) opt[*Class]
```

the class row of `reg` in `file`

### class_named

```mach
pub fun class_named(file: *File, name: str) opt[u16]
```

the index of the class of `file` named `name`

### class_viewed

```mach
pub fun class_viewed(file: *File, name: std.types.view.View) opt[u16]
```

the index of the class of `file` named `name`, a view of text

### first_column

```mach
pub fun first_column(file: *File, format: Format) u32
```

the first column of `file` for `format`, by binary search of the columns, which a file keeps in ascending order of
format, `file.column_count` when it has none. the columns of one format follow it, one per flavour

### numbered_in

```mach
pub fun numbered_in(col: *Column, row: u32) opt[u32]
```

the number column `col` gives row `row`, none when it leaves the register unnumbered

### numbered_by

```mach
pub fun numbered_by(file: *File, col: *Column, number: u32) opt[Id]
```

the register of `file` column `col` gives `number`, none when no register has it

### init

```mach
pub fun init(a: *std.allocator.Allocator, file: *File) res[Available, std.allocator.Error]
```

a view of `file` admitting no row, every slot unbound and every quantity across its domain, which the context it is
made for fills in

### admit

```mach
pub fun admit(v: *Available, row: u32)
```

row `row` of the file admitted by the view, which only the context making it sets

### dnit

```mach
pub fun dnit(v: *Available) err[std.allocator.Error]
```

release a view's storage

### admitted

```mach
pub fun admitted(v: *Available, reg: Id) err[Absent]
```

the register `reg` through the view

| Parameter | |
| :--- | :--- |
| **returns** | ok when the view holds it, or why it does not |

### lookup

```mach
pub fun lookup(v: *Available, name: std.types.view.View) res[Id, Absent]
```

the register spelled exactly `name` through the view, by its name or one of its aliases

| Parameter | |
| :--- | :--- |
| **returns** | the register, or why the view refuses the name |

### bound

```mach
pub fun bound(v: *Available, slot: u8) opt[u8]
```

the quantity slot `slot` binds through the view, none when no binding of it holds or the file has no such slot

### range

```mach
pub fun range(v: *Available, q: u8) masc.core.quantity.Range
```

the multipliers quantity `q` of the file resolves to through the view, the one multiplier 1 for a quantity the file
has not or a view of no file

### multiplier

```mach
pub fun multiplier(v: *Available, slot: u8) opt[u32]
```

the multiplier the slot `slot` resolves to through the view: its bound quantity's when the context fixes it, none when
the context leaves a choice to the implementation, binds no quantity or the file has no such slot

### members

```mach
pub fun members(v: *Available, class: u16) u64
```

the most members the class `class` of `file` has through the view: its count at the largest multiplier its slot's
quantity resolves to, or at the slot's largest legal multiplier when no binding of it holds

### held_members

```mach
pub fun held_members(v: *Available, class: u16) u64
```

the members of class `class` the view holds, counted to the highest numbered one it admits: a register of a higher
number than its extension admits, as x86's xmm16 to xmm31 below avx-512, is not held, though the class counts it

### width

```mach
pub fun width(v: *Available, reg: Id) res[opt[u64], Absent]
```

the bits of each member of the class of `reg` through the view

| Parameter | |
| :--- | :--- |
| **returns** | the width, none when its scale is unknown to the selection, or why the view refuses the register |

### scale_of

```mach
pub fun scale_of(file: *File, row: *Register) opt[u8]
```

the scale a row's footprint varies with, none when it is fixed: its class width, pieces, places and reach take one, and
a tuple's class width the one its members take

### slot_next

```mach
pub fun slot_next(file: *File, slot: opt[u8], m: u64) u64
```

the least legal multiplier of slot `slot` past `m` among the quantities it may bind, 0 when none is, as no multiplier
is 0. a fixed footprint, no slot, has the one multiplier 1. 0 starts at the first

### slot_most

```mach
pub fun slot_most(file: *File, slot: opt[u8]) u64
```

the largest legal multiplier of slot `slot`, 1 for a fixed footprint or a slot binding nothing

### width_most

```mach
pub fun width_most(file: *File, class: u16) u64
```

the most bits a member of class `class` of `file` holds at any legal multiplier of its width's slot

### count_most

```mach
pub fun count_most(file: *File, class: u16) u64
```

the most members class `class` of `file` has at any legal multiplier of its count's slot

### overlap

```mach
pub fun overlap(file: *File, a: *Register, b: *Register) bool
```

whether rows `a` and `b` of `file` share storage at some legal multiplier of each scale and some place of each, which
is what an allocator must assume when the scale or the place is unknown. a may-alias pair, as x87 st0 and mm3,
overlaps

### overlaps_of

```mach
pub fun overlaps_of(a: *std.allocator.Allocator, file: *File) res[Overlaps, std.allocator.Error]
```

the overlap index of `file`, its rows indexed by bank and no row's list built, which `overlaps_dnit` gives back

### overlapping

```mach
pub fun overlapping(o: *Overlaps, row: u32) res[Span, std.allocator.Error]
```

the rows row `row` of `o`'s file shares storage with, itself first, built and kept when first asked. a tuple's are
those of the banks of its members, each once

| Parameter | |
| :--- | :--- |
| **returns** | where they are in `o.rows`, or the allocator's refusal, which leaves `o` as it was |

### overlaps_dnit

```mach
pub fun overlaps_dnit(o: *Overlaps)
```

everything `o` holds given back

### lies

```mach
pub fun lies(file: *File, part: *Register, whole: *Register) opt[Placement]
```

where row `part` of `file` lies within row `whole` at every legal multiplier, one placement whose amounts each vary
linearly with the multiplier, none where it lies within at none or its placements follow no one line. the multipliers
are those of `whole`'s scale, or `part`'s where whole's footprint is fixed, and the placement's per parts name that
slot

### resolve

```mach
pub fun resolve(p: Placement, m: u64) Placement
```

placement `p` at multiplier `m` of its slot, every amount fixed

### same_placement

```mach
pub fun same_placement(a: Placement, b: Placement) bool
```

whether placements `a` and `b` are one at every multiplier

### lying_in

```mach
pub fun lying_in(file: *File, row: u32) Lyings
```

the rows of `file` lying within row `row`, each with its placement, in row order

### view_of

```mach
pub fun view_of(file: *File, part: u16, whole: u16) opt[View]
```

class `part` of `file` as a view within class `whole`, none when the pair is no view

### within

```mach
pub fun within(file: *File, part: *Register, container: *Register, multiplier: u64) opt[Placement]
```

where row `part` of `file` lies within row `container` when every scale has multiplier `multiplier`

| Parameter | |
| :--- | :--- |
| **returns** | the placement, its amounts fixed, none when the rows share no bank, a piece of part is not wholly inside one piece of container at some place of each, or the placement differs between places, so a register with more than one place lies within none and has none within it. a tuple's storage is its members' laid end to end in its class's order, so what lies within a member lies within the tuple past the members before it, and a tuple lies within a row where its members lie within it as one run, each starting where the one before ends, as risc-v's group v2:v3 lies within v0:v1:v2:v3 two registers in |

### extend_of

```mach
pub fun extend_of(row: *Register, stated: opt[Extend]) Extend
```

what a write through row `row` leaves in the part of its bank the row's reach names: `stated`, where the write's
encoding decides it, as a vex write of xmm0 zeroing the rest of ymm0 a legacy sse write keeps, the row's else

### overwrites

```mach
pub fun overwrites(file: *File, written: *Register, other: *Register, stated: opt[Extend]) bool
```

whether a write through row `written` of `file` leaves every bit of row `other` overwritten, at every legal
multiplier of each scale and every place of each: other lies within written's footprint, with the part of the bank
written's reach names where the write, its extension `stated` where its encoding decides one as `extend_of` finds
it, zeroes or sets it. a reach of the whole bank overwrites every row of it. a write through a register flagged ZERO
is discarded and overwrites nothing. the one rule of what a register write kills, so a write of a register with more
than one place kills nothing it does not reach from every place, and nothing else with more than one place unless it
reaches every one. a write through a tuple is a write through each member, each extending as `stated` or its own row
states, and a tuple is overwritten when each of its members is

