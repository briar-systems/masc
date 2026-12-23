[masc](../README.md) / [core](README.md) / **operand**

# masc.core.operand

the operand model every instruction set fills in

a row states what each of its operands admits as an `Operand`, and an
instruction holds one `Value` per operand. the shapes are the kinds of
operand any set has: registers, immediates with scale and range, memory with
its addressing forms, relative targets, enumerants, conditions, register
lists, typed ids, byte literals and markers. a symbolic value with its fixup kind stands where an
immediate, a relative target, a displacement or an id admits one, and is the whole of a marker.

Source: [`src/core/operand.mach`](../../../src/core/operand.mach)

Uses types from [`masc.core.index`](index.md), [`masc.core.register`](register.md), [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Role`](#role) | `def` | how an instruction uses an operand, as bits |
| [`Positions`](#positions) | `def` | operand positions of a row as bits, bit n for operand n, spanning every operand a row can have |
| [`Quantity`](#quantity) | `def` | how many values an operand takes |
| [`FixupKind`](#fixupkind) | `def` | a fixup kind, local to its instruction set, which the set's registration maps to the object model's relocations |
| [`Classes`](#classes) | `rec` | register classes as a pointer to static class indices and a count |
| [`Numbers`](#numbers) | `rec` | register numbers within a class as a pointer to static numbers and a count |
| [`Integers`](#integers) | `rec` | immediate values as a pointer to static values and a count |
| [`Format`](#format) | `def` | what an immediate's number is, the one fact the printer and the parser read |
| [`Sign`](#sign) | `def` | how an immediate's encoded bits read as a number |
| [`Immediate`](#immediate) | `rec` | a number encoded as `bits` bits of `value - bias` |
| [`Content`](#content) | `def` | what a byte literal holds |
| [`Literal`](#literal) | `rec` | bytes a set's kind writes and reads whole, never through slices |
| [`Sized`](#sized) | `rec` | a width an element width is scaled from, with the power of two that scales it |
| [`Element`](#element) | `tag` | how wide each element a register value holds is, which the rules over element widths read, as the risc-v vector overlap rules |
| [`Span`](#span) | `tag` | how many registers one group of a register value covers |
| [`Register`](#register) | `rec` | the registers an operand part admits: a member of any listed class whose number lies in the range from `first`, encoded as its number minus `first` |
| [`Forms`](#forms) | `def` | the addressing forms a memory operand admits beyond base plus displacement, as bits |
| [`Anchor`](#anchor) | `def` | where a distance from the program counter is measured from, as a relative target or a RELATIVE_PC address |
| [`Mode`](#mode) | `def` | how a memory value forms its address |
| [`Memory`](#memory) | `rec` | a memory operand |
| [`Relative`](#relative) | `rec` | a target as an offset from the instruction's start or end |
| [`Enumerant`](#enumerant) | `rec` | one named value of an enumeration |
| [`Group`](#group) | `rec` | operands as one tuple, a quantity applying to the whole tuple, as spir-v's PairIdRefIdRef or an OpSwitch's literal and label |
| [`Enumeration`](#enumeration) | `rec` | the values an enumerant or condition operand admits, the one table the printer and the parser read |
| [`List`](#list) | `rec` | a list of registers |
| [`Typed`](#typed) | `rec` | an id or index into one of a set's id spaces, such as a spir-v result id or a wasm function index |
| [`Shape`](#shape) | `tag` | what an operand admits |
| [`Write`](#write) | `rec` | what one write of a register leaves, in the rest of the register's bank and in the register itself |
| [`Narrowed`](#narrowed) | `rec` | a write's result narrower than its register, the one query a reader tracking values asks |
| [`Operand`](#operand) | `rec` | one operand of a row |
| [`Held`](#held) | `rec` | the part of an operand's role that holds only under some state |
| [`Symbol`](#symbol) | `rec` | a symbol a value refers to |
| [`Address`](#address) | `rec` | a memory value |
| [`Bytes`](#bytes) | `rec` | bytes as a pointer and a count |
| [`Values`](#values) | `rec` | values as a pointer and a count, for register lists, variadic operands, a group's members and an enumerant's params |
| [`Chosen`](#chosen) | `rec` | an enumerant chosen with the params it takes |
| [`Value`](#value) | `tag` | the value an instruction holds for one operand, a group's its members' values in order and an enumerant's its params |

| Functions | |
| :--- | :--- |
| [`step`](#step) | how far past the one before each member of `l` lies in number when the list is consecutive |
| [`narrowed`](#narrowed-1) | what `w` leaves in a register `width` bits wide: the result's bits and what lies above them, none where the result is the whole register |
| [`find`](#find) | the position of `class` in `classes`, -1 when it is not there |
| [`span`](#span-1) | how many numbers `r` admits of a class of `count` registers, 0 when its range starts past the class |
| [`within`](#within) | whether number `n` of a class of `count` registers lies in the range of `r` |
| [`excludes_number`](#excludes_number) | whether `r` excludes number `n` of its range |
| [`excludes_leading`](#excludes_leading) | whether `l` refuses number `n` for its first member, beyond what its member excludes |
| [`holds_number`](#holds_number) | whether `ns` lists number `n` |
| [`excludes_value`](#excludes_value) | whether `imm` excludes the operand value `v` |
| [`member`](#member) | whether `e` admits `value` |
| [`param_count`](#param_count) | how many params the value `value` of `e` takes after it |
| [`param`](#param) | param `k` of those the value `value` of `e` takes after it, its member's or a mask's in ascending bit order, nil past the last |
| [`enumerant`](#enumerant-1) | the enumerant of value `value` taking no params |
| [`inner`](#inner) | the values `v` holds within it: a list's members, a group's or an enumerant's params, NO_VALUES for any other |
| [`move_inner`](#move_inner) | the values `v` holds within it pointed at `at`, as a store that copies them moves them, for a value `inner` names some of |
| [`address_alone`](#address_alone) | the one address the operand `desc` admits, at the one register its base admits with no index or displacement and its segment unstated, as x86's string memory at rsi, none for an operand that admits another |
| [`default_fixup`](#default_fixup) | the fixup kind a symbol in the operand `desc` takes when it states none, NO_FIXUP for an operand that holds no symbol |
| [`shape_fixup`](#shape_fixup) | the fixup kind a symbol in a value of `shape` takes when it states none, as a list member, a group member or an enumerant's param of that shape holds one, NO_FIXUP for a shape that holds no symbol |
| [`address_fixup`](#address_fixup) | the fixup kind a symbol in address `a` of `m` takes when it states none: the pc-relative kind for a RELATIVE_PC address, the displacement's for any other, NO_FIXUP where the operand's addresses hold no symbol |
| [`value_fixup`](#value_fixup) | the fixup kind a symbol in value `v` of the operand `desc` takes when it states none: a memory value's its address's (`address_fixup`), any other value's the operand's default |
| [`symbol_of`](#symbol_of) | the symbol value `v` names, a symbol's or a memory value's displacement, none for a value that names none |
| [`pc_symbol`](#pc_symbol) | the symbol `v` names as a distance from the program counter in the operand `desc`: a relative target's, or a RELATIVE_PC address's displacement |
| [`anchor_of`](#anchor_of) | where the operand `desc` measures a distance from the program counter from, UNSTATED for an operand that measures none |
| [`resolved`](#resolved) | `v`, a value `pc_symbol` names a symbol of, with that symbol replaced by the distance `offset` from its anchor |
| [`equal`](#equal) | whether `a` and `b` are the same value, list and group members, enumerant params and literal bytes compared by content |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_OPERANDS` | `u32` | `16` | the most operands a row has |
| `NONE` | `Role` | `0` |  |
| `READ` | `Role` | `1` |  |
| `WRITE` | `Role` | `2` |  |
| `READ_WRITE` | `Role` | `3` |  |
| `KEEP` | `Role` | `4` |  |
| `MAY_WRITE` | `Role` | `6` |  |
| `NO_POSITIONS` | `Positions` | `0` |  |
| `ALL_POSITIONS` | `Positions` | `0xFFFF_FFFF` |  |
| `ONE` | `Quantity` | `0` |  |
| `OPTIONAL` | `Quantity` | `1` |  |
| `VARIADIC` | `Quantity` | `2` |  |
| `NO_FIXUP` | `FixupKind` | `0` |  |
| `NO_SYMBOL` | `u32` | `0` | the symbol handle that names no symbol |
| `NO_NUMBERS` | `Numbers` | `Numbers{...}` | the empty lists of numbers and values, which exclude nothing |
| `NO_INTEGERS` | `Integers` | `Integers{...}` |  |
| `INTEGER` | `Format` | `0` |  |
| `FLOAT` | `Format` | `1` |  |
| `UNSIGNED` | `Sign` | `0` |  |
| `SIGNED` | `Sign` | `1` |  |
| `EITHER` | `Sign` | `2` |  |
| `STRING` | `Content` | `0` |  |
| `NUMBER` | `Content` | `1` |  |
| `ABSOLUTE` | `Forms` | `0x1` |  |
| `PCREL` | `Forms` | `0x2` |  |
| `PRE` | `Forms` | `0x4` |  |
| `POST` | `Forms` | `0x8` |  |
| `POST_REGISTER` | `Forms` | `0x10` |  |
| `UNSTATED` | `Anchor` | `0` |  |
| `START` | `Anchor` | `1` |  |
| `END` | `Anchor` | `2` |  |
| `OFFSET` | `Mode` | `0` |  |
| `RELATIVE_PC` | `Mode` | `1` |  |
| `PREINDEX` | `Mode` | `2` |  |
| `POSTINDEX` | `Mode` | `3` |  |
| `POSTINDEX_REGISTER` | `Mode` | `4` |  |
| `NO_GROUP` | `Group` | `Group{...}` |  |
| `ADJACENT` | `u8` | `0` | the stride of a list whose members each follow the one before, the zero value |
| `NO_HANDLE` | `u8` | `0` | the handle kind of an id the row gives none |
| `AS_ROW` | `Write` | `Write{...}` |  |
| `ALWAYS` | `Held` | `Held{...}` |  |
| `NO_VALUES` | `Values` | `Values{...}` | the empty values, as an enumerant that takes no params holds |

## Types

### Role

```mach
pub def Role: u8
```

how an instruction uses an operand, as bits. KEEP, only beside WRITE, marks a write of memory that may leave any of
its bytes as they were without reading them, as a string store of a count of 0 or one faulting part way, and a
conditional store whose condition fails. a register's write that may keep its old value reads it, so it is READ_WRITE

### Positions

```mach
pub def Positions: u32
```

operand positions of a row as bits, bit n for operand n, spanning every operand a row can have

### Quantity

```mach
pub def Quantity: u8
```

how many values an operand takes

| Field | Type | |
| :--- | :--- | :--- |
| `ONE` |  | exactly one |
| `OPTIONAL` |  | one or none, as spir-v's `?` operands |
| `VARIADIC` |  | a list of values of the shape, as spir-v's `*` operands and wasm's br_table labels |

### FixupKind

```mach
pub def FixupKind: u16
```

a fixup kind, local to its instruction set, which the set's registration maps to the object model's relocations

### Classes

```mach
pub rec Classes {
    at:  *u16;
    len: u32;
}
```

register classes as a pointer to static class indices and a count

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*u16` | the first class index, nil when the list is empty |
| `len` | `u32` | how many classes the list holds |

### Numbers

```mach
pub rec Numbers {
    at:  *u32;
    len: u32;
}
```

register numbers within a class as a pointer to static numbers and a count

### Integers

```mach
pub rec Integers {
    at:  *i64;
    len: u32;
}
```

immediate values as a pointer to static values and a count

### Format

```mach
pub def Format: u8
```

what an immediate's number is, the one fact the printer and the parser read

| Field | Type | |
| :--- | :--- | :--- |
| `INTEGER` |  | an integer |
| `FLOAT` |  | an ieee 754 binary float of `bits` bits, its value the bit pattern, with no sign, scale or bias. a kind that encodes it narrower, as aarch64 fmov's 8 bits, refuses what it cannot represent |

### Sign

```mach
pub def Sign: u8
```

how an immediate's encoded bits read as a number

| Field | Type | |
| :--- | :--- | :--- |
| `UNSIGNED` |  | from 0 to 2^n - 1, the zero value |
| `SIGNED` |  | two's complement, from -2^(n-1) to 2^(n-1) - 1 |
| `EITHER` |  | either reading, from -2^(n-1) to 2^n - 1, as x86's imm8 takes -1 and 0xff alike. it decodes unsigned, as its bits read |

### Immediate

```mach
pub rec Immediate {
    bits:     u8;
    sign:     Sign;
    extends:  u8;
    scale:    u8;
    bias:     i64;
    fixup:    FixupKind;
    format:   Format;
    excluded: Integers;
}
```

a number encoded as `bits` bits of `value - bias`

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `u8` | the bits of the encoded number, its zero low `scale` bits included |
| `sign` | `Sign` | how the encoded number reads |
| `extends` | `u8` | 0, or the width of the operation a SIGNED number's bits sign-extend to, which its value is read at in either reading: a value of `extends` bits whose bits are the extension of its low `bits`, from -2^(extends-1) to 2^extends - 1, as x86's imm8 of a 32-bit add takes -16 and 0xfffffff0 alike, and of an 8-bit add takes -1 and 0xff. it decodes signed, as the extension reads |
| `scale` | `u8` | the low bits that must be zero, which no field encodes |
| `bias` | `i64` | subtracted before encoding and added back after decoding |
| `fixup` | `FixupKind` | the fixup kind a symbolic value takes by default, NO_FIXUP when the operand admits no symbol |
| `format` | `Format` | whether the number is an integer or a float |
| `excluded` | `Integers` | the values the operand never admits, compared as the operand's value, after the bias is added back and the sign extended. the empty list excludes nothing |

### Content

```mach
pub def Content: u8
```

what a byte literal holds

| Field | Type | |
| :--- | :--- | :--- |
| `STRING` |  | text, its terminator and padding the set's kind adds, so it holds no nul byte |
| `NUMBER` |  | a number of any width in the field table's byte order, as a spir-v context-dependent literal or a wasm v128 |

### Literal

```mach
pub rec Literal {
    max:      u32;
    content:  Content;
    width_of: u8;
}
```

bytes a set's kind writes and reads whole, never through slices

| Field | Type | |
| :--- | :--- | :--- |
| `max` | `u32` | the most bytes it admits |
| `content` | `Content` | what the bytes hold |
| `width_of` | `u8` | the operand whose value resolves the literal's width in the stream's context, by its index plus one, as a spir-v OpConstant's literal takes the width of its result type. 0 for a width the literal states itself |

### Sized

```mach
pub rec Sized {
    operand: u8;
    scale:   i8;
}
```

a width an element width is scaled from, with the power of two that scales it

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the enumerant operand whose value names the width, the width's exponent in bytes, as an sve size field: 0 for bytes, 3 for doublewords |
| `scale` | `i8` | the power of two the named width is multiplied by |

### Element

```mach
pub tag Element: u8 {
    none;
    fixed:  u16;
    state:  i8;
    chosen: Sized;
}
```

how wide each element a register value holds is, which the rules over element widths read, as
the risc-v vector overlap rules

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no width any rule reads: a scalar register, or a register holding no elements |
| `fixed` | `u16` | this many bits, a power of two, as an x86 packed single's 32, a risc-v index's encoded width or a risc-v mask's 1 |
| `state` | `i8` | 2^n times the element width state the instruction does not hold sets, as risc-v's SEW in vtype: 0 for most vector operands, 1 for a widening destination, -1 for the source of vzext.vf2 |
| `chosen` | `Sized` | as an operand's value names it, as an sve register's element size |

### Span

```mach
pub tag Span: u8 {
    fixed: u8;
    scaled;
    packed;
    group: u8;
}
```

how many registers one group of a register value covers

| Case | Payload | |
| :--- | :--- | :--- |
| `fixed` | `u8` | 2^n whatever the state, 0 for one, as an x86 or sve vector register, a risc-v reduction's scalar or a tuple, as vmv2r's group of two, one register of its tuple class |
| `scaled` |  | as many as the state's register multiplier gives elements of the value's width: 2^(m + log2 w - log2 s) for multiplier m, element width w and the state's width s, a fraction of one register when the exponent is negative, as a risc-v group under EMUL. its element width is fixed or the state's, and constraint.group_class names the tuple class a value is under a state |
| `packed` |  | the state's elements one bit each, 2^(m - log2 s) and never past one register, as a risc-v mask |
| `group` | `u8` | this many elements of the value's width as one group, whatever the multiplier, covering as many registers as the state's register length gives it, one where the state states none: a scalar is a group of 1, as a risc-v reduction's ceil(EEW/VLEN), and a vector crypto round's element group of 4, its ceil(EGW/VLEN) |

### Register

```mach
pub rec Register {
    classes:  Classes;
    first:    u32;
    count:    u32;
    excluded: Numbers;
    fields:   u8;
    element:  Element;
    span:     Span;
    unviewed: bool;
}
```

the registers an operand part admits: a member of any listed class whose
number lies in the range from `first`, encoded as its number minus `first`.
the zero range is every number of each class. where no field of a row states
which class a value is in, the class is the first listed that has a register
of the encoded number, as aarch64's x with xzr reads 31 as xzr, so the order
of the classes is meaningful and the set check refuses classes that share a
number there

| Field | Type | |
| :--- | :--- | :--- |
| `classes` | `Classes` | the classes a member may be in, in the order a number no field states the class of is read |
| `first` | `u32` | the lowest number admitted |
| `count` | `u32` | how many numbers are admitted from first, 0 for every number to the class's end |
| `excluded` | `Numbers` | the numbers within a class the range never admits, whichever class holds them. the empty list excludes nothing |
| `fields` | `u8` | the groups a value covers back to back from the register it names, as the fields of a risc-v segment load or store, 1 for one. a group is one register but where a consumer's constraint.Grouping states its length. a memory part's register is always 1 |
| `element` | `Element` | the width of each element the value holds |
| `span` | `Span` | how many registers a group covers under a state, which constraint.grouping reads |
| `unviewed` | `bool` | whether it admits every register of its classes and range whatever the view, as risc-v's `.insn` reads any x, f or v register, whether or not the selection holds the extension that makes the register exist. false for every operand of a row of the catalog |

### Forms

```mach
pub def Forms: u8
```

the addressing forms a memory operand admits beyond base plus displacement, as bits

### Anchor

```mach
pub def Anchor: u8
```

where a distance from the program counter is measured from, as a relative target or a RELATIVE_PC address

| Field | Type | |
| :--- | :--- | :--- |
| `UNSTATED` |  | no anchor, the zero value, which the set's check refuses on a relative operand and on a memory operand admitting PCREL, so a row that forgets its anchor never measures from a default |
| `START` |  | the instruction's start |
| `END` |  | the instruction's end |

### Mode

```mach
pub def Mode: u8
```

how a memory value forms its address

| Field | Type | |
| :--- | :--- | :--- |
| `OFFSET` |  | base plus scaled index plus displacement, any of them absent |
| `RELATIVE_PC` |  | the displacement from the program counter the set defines |
| `PREINDEX` |  | as OFFSET, writing the address back to the base first |
| `POSTINDEX` |  | the base alone, writing base plus displacement back after |
| `POSTINDEX_REGISTER` |  | the base alone, writing base plus the index back after, as aarch64's `ld1 {v0.16b}, [x0], x1` |

### Memory

```mach
pub rec Memory {
    base:       Register;
    index:      Register;
    segment:    Register;
    scales:     u8;
    disp:       Immediate;
    forms:      Forms;
    anchor:     Anchor;
    extends:    Enumeration;
    broadcasts: u8;
    relative:   FixupKind;
}
```

a memory operand

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Register` | the registers a base may be |
| `index` | `Register` | the registers an index may be, no classes when no index is admitted |
| `segment` | `Register` | the registers a segment override may be, no classes when none is admitted |
| `scales` | `u8` | the index scales admitted, bit n for a scale of 1 \<\< n |
| `disp` | `Immediate` | the displacement, its fixup the kind a symbol takes in an address of no RELATIVE_PC mode |
| `forms` | `Forms` | the forms admitted beyond base plus displacement |
| `anchor` | `Anchor` | where a RELATIVE_PC displacement is measured from, as x86's rip is the instruction's end and an aarch64 literal load's pc its start. UNSTATED when the operand does not admit PCREL |
| `extends` | `Enumeration` | how an index may be extended before it is scaled, as aarch64's uxtw, sxtw, lsl and sxtx, the empty enumeration for an index taken as it is |
| `broadcasts` | `u8` | the broadcasts admitted, bit n for one element repeated 2^n times, as x86 evex's `{1to8}` at bit 3. 0 for none |
| `relative` | `FixupKind` | the fixup kind a symbol in a RELATIVE_PC displacement takes when it states none, the pc-relative kind its encoder writes, as x86's rip-relative address takes PC32 where its absolute one takes ABS32. NO_FIXUP when the operand does not admit PCREL |

### Relative

```mach
pub rec Relative {
    offset: Immediate;
    anchor: Anchor;
}
```

a target as an offset from the instruction's start or end

### Enumerant

```mach
pub rec Enumerant {
    name:     str;
    value:    u32;
    requires: masc.core.requirement.Requirement;
    params:   Group;
}
```

one named value of an enumeration

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its spelling |
| `value` | `u32` | its value, or its bit in a mask enumeration |
| `requires` | `masc.core.requirement.Requirement` | what the context must hold for it to be admitted, as a spir-v capability an enumerant needs, none for every context |
| `params` | `Group` | the operands that follow it when it is chosen, as a spir-v decoration's literals. in a mask enumeration each set bit's params follow in bit order. the empty group for none |

### Group

```mach
pub rec Group {
    at:  *Operand;
    len: u32;
}
```

operands as one tuple, a quantity applying to the whole tuple, as spir-v's PairIdRefIdRef or an OpSwitch's
literal and label

### Enumeration

```mach
pub rec Enumeration {
    members: *Enumerant;
    count:   u32;
    mask:    bool;
    names:   masc.core.index.Index;
    numbers: u8;
}
```

the values an enumerant or condition operand admits, the one table the printer and the parser read

| Field | Type | |
| :--- | :--- | :--- |
| `members` | `*Enumerant` | the named values |
| `count` | `u32` | how many members there are |
| `mask` | `bool` | whether a value is any union of members' bits rather than one member |
| `names` | `masc.core.index.Index` | every member by its name, the empty name first when a member has it |
| `numbers` | `u8` | the width of the values it admits by number too, named or not, as aarch64's `dsb #12`, which its syntax writes by number where no member names them, 0 for none. a mask admits none |

### List

```mach
pub rec List {
    member:      Register;
    min:         u8;
    max:         u8;
    consecutive: bool;
    stride:      u8;
    leading:     Numbers;
}
```

a list of registers

| Field | Type | |
| :--- | :--- | :--- |
| `member` | `Register` | the registers every member may be |
| `min` | `u8` | the fewest members |
| `max` | `u8` | the most members |
| `consecutive` | `bool` | whether members must follow each other in number, wrapping within the member range |
| `stride` | `u8` | how far past the one before each member's number lies when consecutive, ADJACENT for the next, as aarch64 sme2's strided `{z0.b, z8.b}` steps 8 |
| `leading` | `Numbers` | the numbers the first member never takes beyond what its member excludes, as aarch64 sme2's `{z0.b - z3.b}` starting at a multiple of 4 or its strided `{z0.b, z8.b}` at no number from 8 to 15. the empty list excludes nothing |

### Typed

```mach
pub rec Typed {
    space:  u16;
    bits:   u8;
    fixup:  FixupKind;
    handle: u8;
    state:  opt[u16];
}
```

an id or index into one of a set's id spaces, such as a spir-v result id or a wasm function index

| Field | Type | |
| :--- | :--- | :--- |
| `space` | `u16` | the set-local id space |
| `bits` | `u8` | the bits of the id |
| `fixup` | `FixupKind` | the fixup kind a symbolic value takes by default, NO_FIXUP when the operand admits no symbol |
| `handle` | `u8` | the kind of handle the id names, as the set numbers its handle kinds, as a spir-v image or sampler, NO_HANDLE for an id the row gives no such kind |
| `state` | `opt[u16]` | the register class whose register of the id's number the operand reads and writes by its role, as a risc-v csr operand names a row of the csr class, none for an id naming no register |

### Shape

```mach
pub tag Shape: u8 {
    register:  Register;
    immediate: Immediate;
    memory:    *Memory;
    relative:  Relative;
    enumerant: Enumeration;
    condition: Enumeration;
    list:      List;
    id:        Typed;
    literal:   Literal;
    marker:    FixupKind;
    group:     Group;
}
```

what an operand admits

| Case | Payload | |
| :--- | :--- | :--- |
| `marker` | `FixupKind` | a symbol no bits hold, which only marks the instruction for the linker, as risc-v's `%tprel_add(sym)` on an add or `%tlsdesc_call(sym)` on a jalr. it admits only a symbol given exactly this fixup kind, which is recorded at the instruction's start |
| `group` | `Group` | a tuple of operands taken as one value, its members' values in order, which the set's kinds place as they do a literal, and the syntax spells joined by its variadic text |

### Write

```mach
pub rec Write {
    extend: opt[masc.core.register.Extend];
    result: u16;
    above:  masc.core.register.Extend;
}
```

what one write of a register leaves, in the rest of the register's bank and in the register itself. the zero value,
AS_ROW, writes the whole register as its row states, which is the deliberate default: only an encoding that decides
the extension, or a write narrower than its register, states another

| Field | Type | |
| :--- | :--- | :--- |
| `extend` | `opt[masc.core.register.Extend]` | what it leaves in the rest of the bank, whatever the register's row states, where the instruction's encoding decides it, as a vex write of xmm0 zeroing the rest of ymm0 that a legacy sse write keeps. none for what the row states |
| `result` | `u16` | the low bits of the register the result is written in, 0 for the whole register, as a single-precision result in a risc-v f register of a selection with d |
| `above` | `masc.core.register.Extend` | what the register holds above the result, as risc-v nan-boxes a narrower float by setting every bit above it (src/unpriv/d-st-ext.adoc, "NaN Boxing of Narrower Values"). UNSTATED where the result is the whole register |

### Narrowed

```mach
pub rec Narrowed {
    bits:  u64;
    above: masc.core.register.Extend;
}
```

a write's result narrower than its register, the one query a reader tracking values asks

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `u64` | the low bits the result is written in |
| `above` | `masc.core.register.Extend` | what every bit of the register above them holds |

### Operand

```mach
pub rec Operand {
    shape:    Shape;
    role:     Role;
    width:    u16;
    quantity: Quantity;
    write:    Write;
    held:     Held;
}
```

one operand of a row

| Field | Type | |
| :--- | :--- | :--- |
| `shape` | `Shape` | what it admits |
| `role` | `Role` | how the instruction uses it under every configuration state and operand value. a role some states or values narrow, as a risc-v vector destination only written under a tail agnostic vtype, is its effect's role rule (`effect.RoleRule`), which `config.role` resolves |
| `width` | `u16` | the bits of data it names, such as a memory access or a register's view |
| `quantity` | `Quantity` | how many values it takes |
| `write` | `Write` | what its write of a register leaves in the rest of the register's bank and above its result, AS_ROW for a whole register written as its row states. only an operand that writes a register states another |
| `held` | `Held` | the part of its role that holds only under a state value code runs under, as an aarch64 one-source float instruction's destination, read only under FPCR.NEP. a reader that knows its context takes the role less that part where the context does not admit it (`constraint.role_under`), and one that does not takes it whole |

### Held

```mach
pub rec Held {
    role:  Role;
    under: masc.core.requirement.Requirement;
}
```

the part of an operand's role that holds only under some state

| Field | Type | |
| :--- | :--- | :--- |
| `role` | `Role` | the bits of the operand's role that hold only under it, NONE for a role every state holds |
| `under` | `masc.core.requirement.Requirement` | the state values it holds under, as the requirement `masc.core.state.admits` reads |

### Symbol

```mach
pub rec Symbol {
    id:     u32;
    addend: i64;
    fixup:  FixupKind;
}
```

a symbol a value refers to

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | the caller's handle for the symbol, never NO_SYMBOL |
| `addend` | `i64` | added to the symbol's value |
| `fixup` | `FixupKind` | the fixup kind, NO_FIXUP for the operand's default |

### Address

```mach
pub rec Address {
    base:      masc.core.register.Id;
    index:     masc.core.register.Id;
    scale:     u8;
    disp:      i64;
    segment:   masc.core.register.Id;
    mode:      Mode;
    symbol:    Symbol;
    extend:    u32;
    broadcast: u8;
}
```

a memory value

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `masc.core.register.Id` | the base register, register.NONE for none |
| `index` | `masc.core.register.Id` | the index register, register.NONE for none |
| `scale` | `u8` | the index scale as a power of two |
| `disp` | `i64` | the displacement, zero when symbol names a symbol |
| `segment` | `masc.core.register.Id` | the segment override, register.NONE for none |
| `mode` | `Mode` | how the address forms |
| `symbol` | `Symbol` | the symbol the displacement refers to, id NO_SYMBOL for none |
| `extend` | `u32` | the value of the member of its operand's extends the index is extended by, 0 for an operand of none |
| `broadcast` | `u8` | the element repeated 2^n times, as `{1to8}` is 3, 0 for none |

### Bytes

```mach
pub rec Bytes {
    at:  *u8;
    len: u32;
}
```

bytes as a pointer and a count. a decoded literal borrows the stream it was read from

### Values

```mach
pub rec Values {
    at:  *Value;
    len: u32;
}
```

values as a pointer and a count, for register lists, variadic operands, a group's members and an enumerant's params

### Chosen

```mach
pub rec Chosen {
    value:  u32;
    params: Values;
}
```

an enumerant chosen with the params it takes

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | its value, or the union of its members' bits in a mask enumeration |
| `params` | `Values` | one value per operand its members take (`params`), in order and a mask's in bit order, NO_VALUES for none |

### Value

```mach
pub tag Value: u8 {
    none;
    register:  masc.core.register.Id;
    immediate: i64;
    memory:    Address;
    relative:  i64;
    symbol:    Symbol;
    enumerant: Chosen;
    condition: u32;
    list:      Values;
    id:        u32;
    literal:   Bytes;
    group:     Values;
}
```

the value an instruction holds for one operand, a group's its members' values in order and an enumerant's its params

## Functions

### step

```mach
pub fun step(l: *List) u64
```

how far past the one before each member of `l` lies in number when the list is consecutive

### narrowed

```mach
pub fun narrowed(w: *Write, width: u64) opt[Narrowed]
```

what `w` leaves in a register `width` bits wide: the result's bits and what lies above them, none where the result
is the whole register

### find

```mach
pub fun find(classes: Classes, class: u16) i64
```

the position of `class` in `classes`, -1 when it is not there

### span

```mach
pub fun span(r: *Register, count: u32) u32
```

how many numbers `r` admits of a class of `count` registers, 0 when its range starts past the class

### within

```mach
pub fun within(r: *Register, n: u32, count: u32) bool
```

whether number `n` of a class of `count` registers lies in the range of `r`

### excludes_number

```mach
pub fun excludes_number(r: *Register, n: u32) bool
```

whether `r` excludes number `n` of its range

### excludes_leading

```mach
pub fun excludes_leading(l: *List, n: u32) bool
```

whether `l` refuses number `n` for its first member, beyond what its member excludes

### holds_number

```mach
pub fun holds_number(ns: Numbers, n: u32) bool
```

whether `ns` lists number `n`

### excludes_value

```mach
pub fun excludes_value(imm: *Immediate, v: i64) bool
```

whether `imm` excludes the operand value `v`

### member

```mach
pub fun member(e: *Enumeration, value: u32) bool
```

whether `e` admits `value`

### param_count

```mach
pub fun param_count(e: *Enumeration, value: u32) u32
```

how many params the value `value` of `e` takes after it

### param

```mach
pub fun param(e: *Enumeration, value: u32, k: u32) *Operand
```

param `k` of those the value `value` of `e` takes after it, its member's or a mask's in ascending bit order, nil past
the last

### enumerant

```mach
pub fun enumerant(value: u32) Value
```

the enumerant of value `value` taking no params

### inner

```mach
pub fun inner(v: *Value) Values
```

the values `v` holds within it: a list's members, a group's or an enumerant's params, NO_VALUES for any other

### move_inner

```mach
pub fun move_inner(v: *Value, at: *Value)
```

the values `v` holds within it pointed at `at`, as a store that copies them moves them, for a value `inner` names some of

### address_alone

```mach
pub fun address_alone(desc: *Operand) opt[Value]
```

the one address the operand `desc` admits, at the one register its base admits with no index or displacement and its
segment unstated, as x86's string memory at rsi, none for an operand that admits another

### default_fixup

```mach
pub fun default_fixup(desc: *Operand) FixupKind
```

the fixup kind a symbol in the operand `desc` takes when it states none, NO_FIXUP for an operand that holds no symbol

### shape_fixup

```mach
pub fun shape_fixup(shape: *Shape) FixupKind
```

the fixup kind a symbol in a value of `shape` takes when it states none, as a list member, a group member or an
enumerant's param of that shape holds one, NO_FIXUP for a shape that holds no symbol

### address_fixup

```mach
pub fun address_fixup(m: *Memory, a: *Address) FixupKind
```

the fixup kind a symbol in address `a` of `m` takes when it states none: the pc-relative kind for a RELATIVE_PC
address, the displacement's for any other, NO_FIXUP where the operand's addresses hold no symbol

### value_fixup

```mach
pub fun value_fixup(desc: *Operand, v: *Value) FixupKind
```

the fixup kind a symbol in value `v` of the operand `desc` takes when it states none: a memory value's its address's
(`address_fixup`), any other value's the operand's default. the fold, the encoder and the printer read it

### symbol_of

```mach
pub fun symbol_of(v: *Value) opt[Symbol]
```

the symbol value `v` names, a symbol's or a memory value's displacement, none for a value that names none

### pc_symbol

```mach
pub fun pc_symbol(desc: *Operand, v: *Value) opt[Symbol]
```

the symbol `v` names as a distance from the program counter in the operand `desc`: a relative target's, or a
RELATIVE_PC address's displacement. none for a value that names none

### anchor_of

```mach
pub fun anchor_of(desc: *Operand) Anchor
```

where the operand `desc` measures a distance from the program counter from, UNSTATED for an operand that measures none

### resolved

```mach
pub fun resolved(v: *Value, offset: i64) Value
```

`v`, a value `pc_symbol` names a symbol of, with that symbol replaced by the distance `offset` from its anchor

### equal

```mach
pub fun equal(a: *Value, b: *Value) bool
```

whether `a` and `b` are the same value, list and group members, enumerant params and literal bytes compared by content

