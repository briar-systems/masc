[masc](../README.md) / [core](README.md) / **field**

# masc.core.field

the field-kind contract every instruction set fills in

a row's encoding is a sequence of fields, each a use of one kind from its
set's field table. a kind writes its piece of the instruction into a byte
stream and reads it back, reporting its length by how far it moves. most
fields are units: a fixed width of bits holding fixed bits and slices of
operands, which `UNIT` and the `pack` and `unpack` helpers serve. a kind
whose length or presence depends on values, such as an x86 memory operand,
a legacy prefix run or a leb128, owns that logic itself. kinds read and
deposit operand parts, so fields can be walked in any order on decode.

Source: [`src/core/field.mach`](../../../src/core/field.mach)

Uses types from [`masc.core.form`](form.md), [`masc.core.operand`](operand.md), [`masc.core.requirement`](requirement.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Order`](#order) | `def` | the byte order units are written in |
| [`Part`](#part) | `def` | a part of an operand a slice addresses |
| [`Slice`](#slice) | `rec` | bits `lo` to `lo + len - 1` of an operand's part at bits `at` up of a unit |
| [`Slices`](#slices) | `rec` | slices as a pointer to static slices and a count |
| [`Field`](#field) | `rec` | one field of a row's encoding |
| [`Fields`](#fields) | `rec` | a row's fields, and the record they all read |
| [`Cause`](#cause) | `tag` | what an encode or decode refused, which a reader branches on, the message being its wording alone |
| [`Refusal`](#refusal) | `rec` | why an encode or decode was refused |
| [`Reach`](#reach) | `def` | how far a walk got through a row's operands before a refusal, ordered so a refusal that got further is of a row that fits the operands closer, which is how the rows tried for one text rank their refusals |
| [`Kind`](#kind) | `rec` | a set's field kind: how one piece of an instruction is written and read |
| [`Table`](#table) | `rec` | a set's field table |
| [`Stream`](#stream) | `rec` | bytes to decode from |
| [`Parts`](#parts) | `rec` | the encoded parts of one operand during a walk |
| [`Fixup`](#fixup) | `rec` | a symbolic operand left for the builder to resolve or relocate |
| [`Encoder`](#encoder) | `rec` | the state an encode walk hands each kind |
| [`Decoder`](#decoder) | `rec` | the state a decode walk hands each kind |
| [`Admissions`](#admissions) | `rec` | storage for the alternatives of the candidates a refusal names, filled by `note` and read by `noted` |

| Functions | |
| :--- | :--- |
| [`refusal`](#refusal-1) | a refusal of `message` about `op` at byte `at` |
| [`unallocated`](#unallocated) | a refusal of operand `op` at byte `at` by the allocator, which refused with `e` |
| [`exhausted`](#exhausted) | a refusal of operand `op` at byte `at` by an operand store too small, which must hold `need` values for the decode to go on, refused as a list length when the model cannot count that many |
| [`crowded`](#crowded) | a refusal at byte `at` by an alternatives store too small, which must hold `need` alternatives to name every one the context does not admit, refused as a list length when the model cannot count that many |
| [`unadmitted`](#unadmitted) | a refusal at byte `at` of what the context does not admit, which it would have admitted holding `required` |
| [`unavailable`](#unavailable) | a refusal of operand `op` at byte `at` naming a register the context does not admit, which it would have admitted holding `required` |
| [`note`](#note) | every alternative of `required` the storage does not hold yet added to it |
| [`noted`](#noted) | the alternatives noted so far, as one requirement |
| [`regrow`](#regrow) | store `v` grown to hold `need` for a decode or read retried, doubled at least, so a need learned a list at a time is retried a logarithmic number of times, and never past the count a store is given |
| [`counted`](#counted) | a store's capacity as the count a decode or read is given, which never passes a u32 |
| [`ones`](#ones) | the low `len` bits set |
| [`has`](#has) | whether `p` holds part `part` |
| [`read`](#read) | the `bytes` bytes at `at` of `s` as one unit in its order |
| [`put`](#put) | the low `bytes` bytes of `unit` appended in the table's order |
| [`patch`](#patch) | the `bytes` bytes at `offset` of the output overwritten with `unit` in the table's order |
| [`peek`](#peek) | the next `bytes` bytes as one unit, without consuming them |
| [`get`](#get) | the next `bytes` bytes as one unit, consumed |
| [`fixup`](#fixup-1) | the fixup of symbolic operand `op` recorded at `offset` from the instruction's start, once per operand |
| [`pack`](#pack) | the unit of `f`: its fixed bits and its slices of the operands' parts |
| [`deposit`](#deposit) | `bits` deposited into part `part` of operand `op` at bit `lo` |
| [`replace`](#replace) | part `part` of operand `op` set to `bits` whatever was deposited before, as a kind that decides the whole part |
| [`clear`](#clear) | part `part` of operand `op` absent, as a kind that finds the encoding holds no such part though a prefix deposited bits of it |
| [`unpack`](#unpack) | the unit of `f` read at `at`: its fixed bits checked and its slices deposited |
| [`limit`](#limit) | the instruction's end declared at `end`, as a spir-v word count declares it |
| [`borrow`](#borrow) | the next `len` bytes, consumed and borrowed from the stream, for a literal a kind places |
| [`place`](#place) | operand `op` decoded as `value` by a kind itself, as a list, a variadic operand, a literal or an enumerant with its params is |
| [`reserve`](#reserve) | a run of `n` pool slots for operand `op` read from byte `at`, its members counted first so the run is reserved before what each holds within it, refused with what the store must hold when the pool has fewer left |
| [`push`](#push) | a pool slot holding `value`, for the members of a list a kind decodes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LITTLE` | `Order` | `0` |  |
| `BIG` | `Order` | `1` |  |
| `NO_OPERAND` | `u8` | `0xFF` | the operand index that names no operand |
| `NO_FIELD` | `u32` | `0xFFFF_FFFF` | the field index of a fixup no field holds, as a marker's |
| `NUMBER` | `Part` | `0` |  |
| `CLASS` | `Part` | `1` |  |
| `INDEX` | `Part` | `2` |  |
| `INDEX_CLASS` | `Part` | `3` |  |
| `SCALE` | `Part` | `4` |  |
| `DISP` | `Part` | `5` |  |
| `SEGMENT` | `Part` | `6` |  |
| `MODE` | `Part` | `7` |  |
| `COUNT` | `Part` | `8` |  |
| `EXTEND` | `Part` | `9` |  |
| `BROADCAST` | `Part` | `10` |  |
| `PARTS` | `u32` | `11` |  |
| `NO_SLICES` | `Slices` | `Slices{...}` |  |
| `ALONE` | `Reach` | `0` |  |
| `TOGETHER` | `Reach` | `1` |  |
| `OUT_OF_RANGE` | `str` | `"the value is out of range"` |  |
| `MISALIGNED` | `str` | `"the value is not a multiple of the operand's scale"` |  |
| `WRONG_CLASS` | `str` | `"the register is of the wrong class"` |  |
| `NOT_FIXED` | `str` | `"the operand takes only its fixed register"` |  |
| `WRONG_KIND` | `str` | `"the operand is of the wrong kind"` |  |
| `NO_REGISTER` | `str` | `"no register has this number in its class"` |  |
| `OUTSIDE_RANGE` | `str` | `"the register is outside the operand's range"` |  |
| `EXCLUDED` | `str` | `"the operand excludes this value"` |  |
| `UNAVAILABLE` | `str` | `"the selection does not make this register available"` |  |
| `NOT_A_MEMBER` | `str` | `"value is not one the operand names"` |  |
| `PARAMS` | `str` | `"the enumerant's params are not the ones its members take"` |  |
| `FORM` | `str` | `"the operand does not admit this addressing form"` |  |
| `FIXED_SEGMENT` | `str` | `"the segment is stated, but the operand fixes it and its value leaves it out as it decodes"` |  |
| `NO_SYMBOL` | `str` | `"operand admits no symbol"` |  |
| `UNMARKED` | `str` | `"the marker symbol is not given its marker's fixup kind"` |  |
| `LIST_LENGTH` | `str` | `"the list's length is out of range"` |  |
| `LITERAL_LENGTH` | `str` | `"the literal's length is out of range"` |  |
| `NUL_IN_STRING` | `str` | `"string holds a nul byte"` |  |
| `NOT_ADJACENT` | `str` | `"list members are not consecutive"` |  |
| `SHARED` | `str` | `"operands share registers the row keeps apart"` |  |
| `OPERAND_COUNT` | `str` | `"the instruction takes another number of operands"` |  |
| `MISMATCH` | `str` | `"fixed bits do not match"` |  |
| `TRUNCATED` | `str` | `"the stream ends inside the instruction"` |  |
| `LENGTH` | `str` | `"the instruction's length disagrees with its fields"` |  |
| `RESHOWN` | `str` | `"the shown values encode to another length than the instruction"` |  |
| `NO_ROW` | `str` | `"no row encodes these bytes"` |  |
| `NOT_ADMITTED` | `str` | `"the selection does not admit the instruction"` |  |
| `DECODE_ONLY` | `str` | `"the row is decode-only"` |  |
| `STORAGE` | `str` | `"the operand storage is exhausted"` |  |
| `MEMORY` | `str` | `"out of memory"` |  |
| `UNIT` | `Kind` | `Kind{...}` | the kind of a fixed-width unit of fixed bits and slices, which every set's table can hold |

## Types

### Order

```mach
pub def Order: u8
```

the byte order units are written in

### Part

```mach
pub def Part: u8
```

a part of an operand a slice addresses

| Field | Type | |
| :--- | :--- | :--- |
| `NUMBER` |  | the number of a register, a memory base or a list's first member less its range's first, or the encoded bits of an immediate, relative target, enumerant, condition or id |
| `CLASS` |  | the position of a register's class in its operand's class list, or a memory base's |
| `INDEX` |  | a memory index's number less its range's first |
| `INDEX_CLASS` |  | the position of a memory index's class in its list |
| `SCALE` |  | a memory index's scale as a power of two |
| `DISP` |  | a memory displacement's encoded bits |
| `SEGMENT` |  | a memory segment override's number less its range's first |
| `MODE` |  | a memory operand's addressing mode |
| `COUNT` |  | a list's, a literal's or a group's length |
| `EXTEND` |  | the value of a memory index's extend among its operand's extends |
| `BROADCAST` |  | a memory operand's broadcast, the element repeated 2^n times |

### Slice

```mach
pub rec Slice {
    operand: u8;
    part:    Part;
    lo:      u8;
    len:     u8;
    at:      u8;
    invert:  bool;
}
```

bits `lo` to `lo + len - 1` of an operand's part at bits `at` up of a unit

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand index in the row |
| `part` | `Part` | the part of the operand |
| `lo` | `u8` | the lowest bit of the part taken |
| `len` | `u8` | how many bits are taken |
| `at` | `u8` | the bit of the unit the lowest bit lands on |
| `invert` | `bool` | whether the bits are stored inverted, as x86's vvvv and evex r' |

### Slices

```mach
pub rec Slices {
    at:  *Slice;
    len: u32;
}
```

slices as a pointer to static slices and a count

### Field

```mach
pub rec Field {
    kind:    u16;
    width:   u8;
    fixed:   u64;
    mask:    u64;
    slices:  Slices;
    operand: u8;
    param:   u64;
}
```

one field of a row's encoding

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u16` | the kind's row in the set's field table |
| `width` | `u8` | the bits of the field, a multiple of 8 up to 64 for a unit a kind packs, and up to 248 for a kind that writes its bytes itself with no fixed bits or slices |
| `fixed` | `u64` | the bits the row fixes, under mask |
| `mask` | `u64` | which bits of the unit are fixed |
| `slices` | `Slices` | where operand parts land in the unit |
| `operand` | `u8` | the operand a compound kind encodes whole, NO_OPERAND when none |
| `param` | `u64` | a parameter the kind defines, such as an aarch64 bitmask's widths |

### Fields

```mach
pub rec Fields {
    at:   *Field;
    len:  u32;
    data: ptr;
}
```

a row's fields, and the record they all read

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Field` | the first of the static fields |
| `len` | `u32` | how many there are |
| `data` | `ptr` | a static record of the type the set's kinds read, nil for a row whose kinds read none, as an x86 row's opcode, map, operand size and operand positions. the row is its one owner, so rows of the same fields share them |

### Cause

```mach
pub tag Cause: u8 {
    admission;
    unavailable;
    value;
    memory:  std.allocator.Error;
    storage: u32;
    noted:   u32;
}
```

what an encode or decode refused, which a reader branches on, the message being its wording alone

| Case | Payload | |
| :--- | :--- | :--- |
| `admission` |  | the row, which the selection does not admit |
| `unavailable` |  | a register the instruction names or touches, which the selection does not hold |
| `value` |  | anything else: a value, a field, the operand count or the stream |
| `memory` | `std.allocator.Error` | the allocator, which refused what the encode or decode needed with this error |
| `storage` | `u32` | the operand store, which must hold at least this many values, the operands and their list members, for the decode to go on. a decode retried with that many may report more, as a later list is read |
| `noted` | `u32` | the alternatives store, which must hold at least this many for the refusal to name every alternative the context does not admit |

### Refusal

```mach
pub rec Refusal {
    message:  str;
    cause:    Cause;
    operand:  u8;
    at:       usize;
    requires: masc.core.requirement.Requirement;
    reach:    Reach;
}
```

why an encode or decode was refused

| Field | Type | |
| :--- | :--- | :--- |
| `message` | `str` | the diagnostic, one of the wordings below or a set's own |
| `cause` | `Cause` | what it refused |
| `operand` | `u8` | the operand refused, NO_OPERAND when the refusal is not about one |
| `at` | `usize` | the byte offset in the stream the refusal is at |
| `requires` | `masc.core.requirement.Requirement` | what the context must hold to admit what was refused, `requirement.NO_ALTERNATIVES` for a refusal of a value |
| `reach` | `Reach` | how far the walk got through the row's operands before it refused, ALONE unless every one was admitted |

### Reach

```mach
pub def Reach: u8
```

how far a walk got through a row's operands before a refusal, ordered so a refusal that got further is of a row that
fits the operands closer, which is how the rows tried for one text rank their refusals

| Field | Type | |
| :--- | :--- | :--- |
| `ALONE` |  | refused before every operand was admitted on its own, as the row itself or one operand's shape refuses |
| `TOGETHER` |  | every operand admitted on its own and refused for what they hold together, as a constraint they break, a register they touch or a field's admission of them |

### Kind

```mach
pub rec Kind {
    name:     str;
    admit:    fun(*Encoder, *Field) err[Refusal];
    encode:   fun(*Encoder, *Field) err[Refusal];
    decode:   fun(*Decoder, *Field) err[Refusal];
    finish:   fun(*Encoder, *Field, usize) err[Refusal];
    complete: fun(*Decoder, *Field, usize) err[Refusal];
    check:    fun(*Field, ptr, *masc.core.operand.Operand, u32) opt[str];
}
```

a set's field kind: how one piece of an instruction is written and read

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name diagnostics and generators spell |
| `admit` | `fun(*Encoder, *Field) err[Refusal]` | nil, or refuses the operand values encode refuses beyond what each operand's shape admits, as a value one operand may take only for some value of another, without writing: the encoder it is handed has no output |
| `encode` | `fun(*Encoder, *Field) err[Refusal]` | writes the field for the instruction's operands |
| `decode` | `fun(*Decoder, *Field) err[Refusal]` | reads the field and deposits its operand parts |
| `finish` | `fun(*Encoder, *Field, usize) err[Refusal]` | nil, or patches the field at the given offset once the instruction's length is known |
| `complete` | `fun(*Decoder, *Field, usize) err[Refusal]` | nil, or completes the parts the field decides once every field is read, given the offset it was read at, as a prefix whose presence decides which register the bits later fields deposit name |
| `check` | `fun(*Field, ptr, *masc.core.operand.Operand, u32) opt[str]` | nil, or what is wrong with a field of the kind in a row of the given operands and their count, none when nothing is, asked with the record the row holds, as of an x86 opcode whose ModRM names an immediate. nothing in masc asks it yet |

### Table

```mach
pub rec Table {
    kinds: **Kind;
    count: u32;
    order: Order;
}
```

a set's field table

| Field | Type | |
| :--- | :--- | :--- |
| `kinds` | `**Kind` | the kinds, each field naming one by its index, held by pointer so a table can hold another module's kind |
| `count` | `u32` | how many kinds there are |
| `order` | `Order` | the byte order of its units |

### Stream

```mach
pub rec Stream {
    data:  *u8;
    len:   usize;
    order: Order;
}
```

bytes to decode from

### Parts

```mach
pub rec Parts {
    bits:     [11]u64;
    present:  u16;
    symbolic: bool;
    recorded: bool;
    direct:   bool;
    fixup:    masc.core.operand.FixupKind;
    symbol:   masc.core.operand.Symbol;
}
```

the encoded parts of one operand during a walk

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `[11]u64` | each part's bits |
| `present` | `u16` | one bit per part a value or a field set |
| `symbolic` | `bool` | whether the value is a symbol, encoded as zero and left to a fixup |
| `recorded` | `bool` | whether its fixup has been recorded |
| `direct` | `bool` | whether a kind wrote the decoded value itself |
| `fixup` | `masc.core.operand.FixupKind` | the fixup kind a symbolic value takes |
| `symbol` | `masc.core.operand.Symbol` | the symbol a symbolic value refers to |

### Fixup

```mach
pub rec Fixup {
    kind:    masc.core.operand.FixupKind;
    operand: u8;
    field:   u32;
    offset:  usize;
    symbol:  u32;
    addend:  i64;
}
```

a symbolic operand left for the builder to resolve or relocate

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `masc.core.operand.FixupKind` | the set-local fixup kind |
| `operand` | `u8` | the operand it fills |
| `field` | `u32` | the field holding it, NO_FIELD for a marker |
| `offset` | `usize` | the byte offset of the bytes it patches, from the instruction's start, 0 for a marker |
| `symbol` | `u32` | the symbol |
| `addend` | `i64` | added to the symbol's value |

### Encoder

```mach
pub rec Encoder {
    ctx:      *masc.core.state.Context;
    table:    *Table;
    operands: *masc.core.operand.Operand;
    values:   *masc.core.operand.Value;
    parts:    *Parts;
    count:    u32;
    form:     *masc.core.form.Form;
    out:      *std.collections.vector.Vector[u8];
    fixups:   *std.collections.vector.Vector[Fixup];
    start:    usize;
    field:    u32;
    data:     ptr;
}
```

the state an encode walk hands each kind

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `*masc.core.state.Context` | the context the instruction is encoded under, which a kind may read, as x86's operand size by its width |
| `table` | `*Table` | the set's field table |
| `operands` | `*masc.core.operand.Operand` | the row's operands |
| `values` | `*masc.core.operand.Value` | the instruction's values, one per operand |
| `parts` | `*Parts` | the encoded parts, one per operand |
| `count` | `u32` | how many operands there are |
| `form` | `*masc.core.form.Form` | the instruction's encoding form, which a kind reads to choose among its encodings |
| `out` | `*std.collections.vector.Vector[u8]` | the stream written to, nil when a kind only admits |
| `fixups` | `*std.collections.vector.Vector[Fixup]` | where symbolic operands are recorded, nil when a kind only admits |
| `start` | `usize` | the instruction's offset in out |
| `field` | `u32` | the index of the field being encoded |
| `data` | `ptr` | the record the row's fields read (`Fields.data`) |

### Decoder

```mach
pub rec Decoder {
    ctx:      *masc.core.state.Context;
    table:    *Table;
    operands: *masc.core.operand.Operand;
    values:   *masc.core.operand.Value;
    parts:    *Parts;
    count:    u32;
    form:     *masc.core.form.Form;
    in:       Stream;
    start:    usize;
    at:       usize;
    end:      usize;
    declared: bool;
    pool:     *masc.core.operand.Value;
    used:     u32;
    cap:      u32;
    data:     ptr;
}
```

the state a decode walk hands each kind

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `*masc.core.state.Context` | the context the instruction is decoded under, which a kind may read |
| `table` | `*Table` | the set's field table |
| `operands` | `*masc.core.operand.Operand` | the row's operands |
| `values` | `*masc.core.operand.Value` | the decoded values, one per operand |
| `parts` | `*Parts` | the decoded parts, one per operand |
| `count` | `u32` | how many operands there are |
| `form` | `*masc.core.form.Form` | the encoding form read, PREFERRED until a kind writes the bits of an encoding the zero form would not choose |
| `in` | `Stream` | the stream read from |
| `start` | `usize` | the instruction's offset in the stream |
| `at` | `usize` | the offset of the next byte to read |
| `end` | `usize` | the offset reads stop at, the stream's end until a field declares the length |
| `declared` | `bool` | whether a field declared the instruction's length |
| `pool` | `*masc.core.operand.Value` | storage for list members, after the operand values |
| `used` | `u32` | how many pool slots are taken |
| `cap` | `u32` | how many pool slots there are |
| `data` | `ptr` | the record the row's fields read (`Fields.data`) |

### Admissions

```mach
pub rec Admissions {
    at:   *masc.core.requirement.Alternative;
    cap:  u32;
    used: u32;
}
```

storage for the alternatives of the candidates a refusal names, filled by `note` and read by `noted`

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*masc.core.requirement.Alternative` | the first slot |
| `cap` | `u32` | how many slots there are |
| `used` | `u32` | how many are taken |

## Functions

### refusal

```mach
pub fun refusal(message: str, op: u8, at: usize) Refusal
```

a refusal of `message` about `op` at byte `at`

### unallocated

```mach
pub fun unallocated(e: std.allocator.Error, op: u8, at: usize) Refusal
```

a refusal of operand `op` at byte `at` by the allocator, which refused with `e`

### exhausted

```mach
pub fun exhausted(need: u64, op: u8, at: usize) Refusal
```

a refusal of operand `op` at byte `at` by an operand store too small, which must hold `need` values for the decode to
go on, refused as a list length when the model cannot count that many

### crowded

```mach
pub fun crowded(need: u64, at: usize) Refusal
```

a refusal at byte `at` by an alternatives store too small, which must hold `need` alternatives to name every one the
context does not admit, refused as a list length when the model cannot count that many

### unadmitted

```mach
pub fun unadmitted(required: masc.core.requirement.Requirement, at: usize) Refusal
```

a refusal at byte `at` of what the context does not admit, which it would have admitted holding `required`

### unavailable

```mach
pub fun unavailable(required: masc.core.requirement.Requirement, op: u8, at: usize) Refusal
```

a refusal of operand `op` at byte `at` naming a register the context does not admit, which it would have admitted
holding `required`

### note

```mach
pub fun note(a: *Admissions, required: masc.core.requirement.Requirement) bool
```

every alternative of `required` the storage does not hold yet added to it

| Parameter | |
| :--- | :--- |
| **returns** | false when the storage is full, with the alternatives that fit added |

### noted

```mach
pub fun noted(a: *Admissions) masc.core.requirement.Requirement
```

the alternatives noted so far, as one requirement

### regrow

```mach
pub fun regrow[T](v: *std.collections.vector.Vector[T], need: u32) res[bool, std.allocator.Error]
```

store `v` grown to hold `need` for a decode or read retried, doubled at least, so a need learned a list at a time is
retried a logarithmic number of times, and never past the count a store is given

| Parameter | |
| :--- | :--- |
| **returns** | whether it grew, false when it already holds `need`, as a retry that states no larger need would only fail again and is refused instead, or the allocator's error |

### counted

```mach
pub fun counted(cap: usize) u32
```

a store's capacity as the count a decode or read is given, which never passes a u32

### ones

```mach
pub fun ones(len: u8) u64
```

the low `len` bits set

### has

```mach
pub fun has(p: *Parts, part: Part) bool
```

whether `p` holds part `part`

### read

```mach
pub fun read(s: *Stream, at: usize, bytes: u8) res[u64, Refusal]
```

the `bytes` bytes at `at` of `s` as one unit in its order

### put

```mach
pub fun put(enc: *Encoder, unit: u64, bytes: u8) err[Refusal]
```

the low `bytes` bytes of `unit` appended in the table's order

### patch

```mach
pub fun patch(enc: *Encoder, offset: usize, unit: u64, bytes: u8)
```

the `bytes` bytes at `offset` of the output overwritten with `unit` in the table's order

### peek

```mach
pub fun peek(dec: *Decoder, bytes: u8) res[u64, Refusal]
```

the next `bytes` bytes as one unit, without consuming them

### get

```mach
pub fun get(dec: *Decoder, bytes: u8) res[u64, Refusal]
```

the next `bytes` bytes as one unit, consumed

### fixup

```mach
pub fun fixup(enc: *Encoder, op: u8, offset: usize) err[Refusal]
```

the fixup of symbolic operand `op` recorded at `offset` from the instruction's start, once per operand

### pack

```mach
pub fun pack(enc: *Encoder, f: *Field) res[u64, Refusal]
```

the unit of `f`: its fixed bits and its slices of the operands' parts. a
symbolic operand a slice takes is recorded as a fixup at the current offset

### deposit

```mach
pub fun deposit(dec: *Decoder, op: u8, part: Part, bits: u64, lo: u8)
```

`bits` deposited into part `part` of operand `op` at bit `lo`

### replace

```mach
pub fun replace(dec: *Decoder, op: u8, part: Part, bits: u64)
```

part `part` of operand `op` set to `bits` whatever was deposited before, as a kind that decides the whole part

### clear

```mach
pub fun clear(dec: *Decoder, op: u8, part: Part)
```

part `part` of operand `op` absent, as a kind that finds the encoding holds no such part though a prefix deposited
bits of it

### unpack

```mach
pub fun unpack(dec: *Decoder, f: *Field, unit: u64, at: usize) err[Refusal]
```

the unit of `f` read at `at`: its fixed bits checked and its slices deposited

### limit

```mach
pub fun limit(dec: *Decoder, end: usize) err[Refusal]
```

the instruction's end declared at `end`, as a spir-v word count declares it

### borrow

```mach
pub fun borrow(dec: *Decoder, len: usize) res[masc.core.operand.Bytes, Refusal]
```

the next `len` bytes, consumed and borrowed from the stream, for a literal a kind places

### place

```mach
pub fun place(dec: *Decoder, op: u8, value: masc.core.operand.Value)
```

operand `op` decoded as `value` by a kind itself, as a list, a variadic operand, a literal or an enumerant with its
params is

### reserve

```mach
pub fun reserve(dec: *Decoder, n: u64, op: u8, at: usize) res[*masc.core.operand.Value, Refusal]
```

a run of `n` pool slots for operand `op` read from byte `at`, its members counted first so the run is reserved before
what each holds within it, refused with what the store must hold when the pool has fewer left

### push

```mach
pub fun push(dec: *Decoder, value: masc.core.operand.Value) res[*masc.core.operand.Value, Refusal]
```

a pool slot holding `value`, for the members of a list a kind decodes

