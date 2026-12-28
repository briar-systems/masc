[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **typing**

# masc.isa.spirv.typing

the types a spir-v row operates on, which the grammar does not state, since it names every value an IdRef

a typing holds a row's slots, its result and its own operands by their index among the row's operands, to forms: the
number a slot's type is a scalar or vector of, its shape, its component count, width and widest width, how it relates to the
type of another slot, whether it must be a constant, up to which version, of what value and under which of the
row's image Dims, and which components a literal's values index. a pointer slot's form holds the type it points to, and
a slot is a pointer where its form says so or where the row reads or writes memory through it, and no other slot a form
holds takes a pointer. a typed row states as well the types its data operand may be, the type it points to where it
is a pointer, and what each needs: a 64-bit atomic Int64Atomics, a dot product's packed scalar, 4x8-bit vector or
other vector its own input capability. the generator writes the typings of
gen/data/spirv/typings.txt into gen_typing, sorted by row, and a row with no typing states no types, so a declaration
of it is held to its operand kinds alone. a typing holds as well the members of the record a slot's type is, a pointer
slot's being the record it points to, each to a form, as FrexpStruct's result is a significand of its operand's type and
a 32-bit exponent of its lanes, and the parts its slots' handle types must have, as a matrix multiply's columns are its
right operand's. a reader holds a declaration to the forms where it is declared and a call to the typed
capabilities where the storage it reaches is known.

Source: [`src/isa/spirv/typing.mach`](../../../../src/isa/spirv/typing.mach)

Uses types from [`masc.core.requirement`](../../core/requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Class`](#class) | `def` | the number a slot's type is a scalar or a vector of |
| [`Shape`](#shape) | `def` | whether a slot's type is a scalar, a vector, or either, or an array whose length the program sets at run time, the last member of a storage buffer's record, as `[0]T` declares it |
| [`Relation`](#relation) | `def` | how a slot's type relates to the type of the slot `to`, a pointer slot's being the type it points to |
| [`Pointed`](#pointed) | `def` | whether a slot is a pointer though the row reads and writes nothing through it |
| [`Value`](#value) | `def` | what a constant slot's value must be |
| [`Form`](#form) | `rec` | what one slot's type must be |
| [`Member`](#member) | `rec` | what one member of the record a slot's type is must be, a pointer slot's being the record it points to |
| [`Typed`](#typed) | `rec` | one type a typed row's data operand or its result may be, or point to, and what a use of it needs |
| [`Presence`](#presence) | `rec` | an optional operand a call passes exactly when an enumerant operand holds one value, as a subgroup operation's ClusterSize follows its ClusteredReduce, which the grammar does not state, since the enumerant brings no params, or one every call passes, as a cooperative matrix load's Stride, which every memory layout reads |
| [`Composite`](#composite) | `rec` | the version from which a row takes a composite other than a vector, a structure, array, matrix or cooperative matrix, which the specification states in its prose and the grammar does not, as a select's objects are |
| [`Imaged`](#imaged) | `rec` | what an image instruction holds its image and its Image Operands to, which spir-v's image instructions and the vulkan environment state and the grammar does not |
| [`Executes`](#executes) | `rec` | the execution models an instruction executes in, which the specification states in its prose and the grammar does not, as the derivatives and the implicit-lod forms execute in Fragment |
| [`Part`](#part) | `rec` | what one operand of the type instruction of a handle slot must be, its operands numbered as that instruction's row numbers them, as the Rows of the right matrix of a multiply are the Columns of the left |
| [`Typing`](#typing) | `rec` | the forms, typed types, type parts and image rules of one row |
| [`Format`](#format) | `rec` | the number an image format's texels are read as, which vulkan's image format and type matching states and the grammar does not: an image of the format reads and writes texels of that class and width, the format storing `lanes` of their components |
| [`Encoding`](#encoding) | `rec` | the instructions that may use an object whose type is or includes a float of one encoding, which an extension's validation rules state and the grammar does not |

| Functions | |
| :--- | :--- |
| [`format_of`](#format_of) | the format of value `value` among `at`'s `len` formats, sorted by value, none for a format with none, as Unknown |
| [`encoding_of`](#encoding_of) | the encoding of value `value` among `at`'s `len` encodings, none for one no rule holds |
| [`encoding_admits`](#encoding_admits) | whether the core row at `row` may use an object of encoding `e` |
| [`typed_as`](#typed_as) | whether relation `r` makes a slot's type the type of the slot it names, an integer's signedness aside |
| [`of`](#of) | the typing of the row at `row` among `at`'s `len` typings, sorted by row, none for a row with none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ANY` | `Class` | `0` |  |
| `FLOAT` | `Class` | `1` |  |
| `INTEGER` | `Class` | `2` |  |
| `SIGNED` | `Class` | `3` |  |
| `UNSIGNED` | `Class` | `4` |  |
| `NUMBER` | `Class` | `5` |  |
| `TRUTH` | `Class` | `6` |  |
| `EITHER` | `Shape` | `0` |  |
| `SCALAR` | `Shape` | `1` |  |
| `VECTOR` | `Shape` | `2` |  |
| `RUNTIME` | `Shape` | `3` |  |
| `NONE` | `Relation` | `0` |  |
| `SAME` | `Relation` | `1` |  |
| `COMPONENT` | `Relation` | `2` |  |
| `LANES` | `Relation` | `3` |  |
| `TEXEL` | `Relation` | `4` |  |
| `FORMAT` | `Relation` | `5` |  |
| `COMPOSED` | `Relation` | `6` |  |
| `ELEMENT` | `Relation` | `7` |  |
| `COUNT` | `Relation` | `8` |  |
| `CHAIN` | `Relation` | `9` |  |
| `LIKE` | `Relation` | `10` |  |
| `WIDE` | `Relation` | `11` |  |
| `LAST_OF` | `Relation` | `12` |  |
| `VALUE` | `Pointed` | `0` |  |
| `POINTER` | `Pointed` | `1` |  |
| `PHYSICAL` | `Pointed` | `2` |  |
| `COMPARED` | `Pointed` | `3` |  |
| `ANY_VALUE` | `Value` | `0` |  |
| `ZERO` | `Value` | `1` |  |
| `POWER` | `Value` | `2` |  |
| `RESULT` | `u8` | `0xFF` | the slot of a row's result, which no operand index reaches |
| `ABSENT` | `u8` | `0xFE` | a slot no fact names |
| `LAST` | `u8` | `0xFF` | the last member of a record, whatever its member count |
| `NO_CAPABILITY` | `masc.core.requirement.Id` | `0xFFFF_FFFF` | no capability, where a fact names one only where something needs it |
| `NO_VERSION` | `masc.core.requirement.Id` | `0xFFFF_FFFF` | the version of a rule no version lifts |
| `EITHER_WAY` | `u8` | `0` | whether an image must hold a property, must not, or may either way |
| `YES` | `u8` | `1` |  |
| `NO` | `u8` | `2` |  |

## Types

### Class

```mach
pub def Class: u8
```

the number a slot's type is a scalar or a vector of

| Field | Type | |
| :--- | :--- | :--- |
| `ANY` |  | any type the slot's kind admits |
| `FLOAT` |  | floats |
| `INTEGER` |  | integers of either signedness |
| `SIGNED` |  | signed integers |
| `UNSIGNED` |  | unsigned integers |
| `NUMBER` |  | integers or floats |
| `TRUTH` |  | a truth value, which the program holds as an integer of 1 or 0 and the instruction as spir-v's boolean |

### Shape

```mach
pub def Shape: u8
```

whether a slot's type is a scalar, a vector, or either, or an array whose length the program sets at run time, the
last member of a storage buffer's record, as `[0]T` declares it

### Relation

```mach
pub def Relation: u8
```

how a slot's type relates to the type of the slot `to`, a pointer slot's being the type it points to

| Field | Type | |
| :--- | :--- | :--- |
| `NONE` |  | to no other slot |
| `SAME` |  | it is that type |
| `COMPONENT` |  | it is that type's component, a scalar's being itself |
| `LANES` |  | it has as many components as that type |
| `TEXEL` |  | its component is the texel scalar of the image that slot is, a sampled image's being its image's |
| `FORMAT` |  | as TEXEL, with at least as many components as the image's format stores, any for an unknown format |
| `COMPOSED` |  | it is a sampled image whose image is that slot's type |
| `ELEMENT` |  | its component is that slot's component, of any component count |
| `COUNT` |  | it takes as many values as that slot has components, a variadic operand's values one each |
| `CHAIN` |  | it is a pointer into the storage class that slot's pointer points into, to the type the index operands after that slot reach in what that pointer points to |
| `LIKE` |  | it has as many components as that type, of its class and width, an integer of either signedness |
| `WIDE` |  | its component is at least as wide as the component of the vector that slot is, and is held to nothing where that slot is a scalar, as a packed scalar's components are narrower than the scalar |
| `LAST_OF` |  | a literal's value is the index of the last member of the record that slot's type is, a pointer slot's being the record it points to, as OpArrayLength's Array member |

### Pointed

```mach
pub def Pointed: u8
```

whether a slot is a pointer though the row reads and writes nothing through it

| Field | Type | |
| :--- | :--- | :--- |
| `VALUE` |  | it is no such pointer |
| `POINTER` |  | it is a pointer, logical or physical |
| `PHYSICAL` |  | it is a physical pointer, an address, as a conversion between pointers and integers takes |
| `COMPARED` |  | it is a pointer the row compares, which a logical pointer is only under variable pointers, into StorageBuffer or Workgroup memory (spir-v 1.6, 2.16.1, logical addressing) |

### Value

```mach
pub def Value: u8
```

what a constant slot's value must be

| Field | Type | |
| :--- | :--- | :--- |
| `ANY_VALUE` |  | any value |
| `ZERO` |  | zero in every component, as a SubpassData image's coordinate |
| `POWER` |  | a power of two, so at least 1, as a clustered operation's ClusterSize |

### Form

```mach
pub rec Form {
    slot:     u8;
    pointer:  Pointed;
    class:    Class;
    shape:    Shape;
    lanes:    u8;
    bits:     u8;
    widest:   u8;
    relation: Relation;
    to:       u8;
    constant: bool;
    until:    masc.core.requirement.Id;
    value:    Value;
    dims:     u32;
    within:   u32;
}
```

what one slot's type must be

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u8` | the row operand it holds, RESULT for the result |
| `pointer` | `Pointed` | whether it is a pointer the row reads and writes nothing through, and of which kind, the rest of its form holding the type it points to |
| `class` | `Class` | the number its type is a scalar or vector of |
| `shape` | `Shape` | whether it is a scalar, a vector or either |
| `lanes` | `u8` | its component count, 0 for any |
| `bits` | `u8` | its component's width, 0 for any |
| `widest` | `u8` | its component's widest width, 0 for any |
| `relation` | `Relation` | how it relates to slot `to` |
| `to` | `u8` | the row operand it relates to, RESULT for the result |
| `constant` | `bool` | whether it must be the id of a constant instruction |
| `until` | `masc.core.requirement.Id` | the version from which it need not be, NO_VERSION where every version holds it |
| `value` | `Value` | what the constant's value must be |
| `dims` | `u32` | the Dims of the row's image under which it must be a constant of that value, bit n for the Dim of value n, 0 for any |
| `within` | `u32` | the slots each of its values indexes a component of, taken in order as one run of components, bit n for slot n, 0 for none. a value of all ones indexes no component, as spir-v's undefined component |

### Member

```mach
pub rec Member {
    index: u8;
    form:  Form;
}
```

what one member of the record a slot's type is must be, a pointer slot's being the record it points to. a record
whose members a typing names by index has exactly those members, and one whose last member it names any number

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `u8` | the member, LAST for the last |
| `form` | `Form` | what its type must be, its slot the slot whose record it is a member of. a member is a value, never a pointer |

### Typed

```mach
pub rec Typed {
    float:    bool;
    bits:     u8;
    lanes:    u8;
    requires: masc.core.requirement.Requirement;
}
```

one type a typed row's data operand or its result may be, or point to, and what a use of it needs. a row's types are
taken in order, the first that holds the type deciding

| Field | Type | |
| :--- | :--- | :--- |
| `float` | `bool` | whether it is a float or a vector of floats, else of integers of either signedness |
| `bits` | `u8` | its component's width, 0 for any |
| `lanes` | `u8` | its component count, 1 for a scalar, 0 for a vector of any count |
| `requires` | `masc.core.requirement.Requirement` | what a use of it needs, its alternatives the narrowest first, NO_ALTERNATIVES for nothing |

### Presence

```mach
pub rec Presence {
    operand:  u8;
    when:     u8;
    value:    u32;
    constant: bool;
    why:      str;
}
```

an optional operand a call passes exactly when an enumerant operand holds one value, as a subgroup operation's
ClusterSize follows its ClusteredReduce, which the grammar does not state, since the enumerant brings no params, or
one every call passes, as a cooperative matrix load's Stride, which every memory layout reads

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the optional operand, ABSENT for none |
| `when` | `u8` | the enumerant operand, ABSENT where every call passes the operand |
| `value` | `u32` | the value that brings it |
| `constant` | `bool` | whether it must be a constant |
| `why` | `str` | why every call passes it, for a refusal to quote, nil where a value brings it |

### Composite

```mach
pub rec Composite {
    since:  masc.core.requirement.Id;
    scalar: u8;
    why:    str;
}
```

the version from which a row takes a composite other than a vector, a structure, array, matrix or cooperative matrix,
which the specification states in its prose and the grammar does not, as a select's objects are. before it, the row's
result and the operands its forms give the result's type are none

| Field | Type | |
| :--- | :--- | :--- |
| `since` | `masc.core.requirement.Id` | the version |
| `scalar` | `u8` | the row operand that is a scalar in a call with one, as a select's Condition |
| `why` | `str` | the rule, for a refusal to quote |

### Imaged

```mach
pub rec Imaged {
    image:        u8;
    mask:         u8;
    admits:       u32;
    one:          u32;
    exclusive:    u32;
    paired:       u32;
    pairing:      u32;
    sampled:      u32;
    uncubed:      u32;
    constants:    u32;
    dims:         u32;
    depth:        bool;
    multisampled: u8;
    arrayed:      u8;
    levels:       u8;
    unformatted:  masc.core.requirement.Id;
    formats:      u64;
}
```

what an image instruction holds its image and its Image Operands to, which spir-v's image instructions and the
vulkan environment state and the grammar does not

| Field | Type | |
| :--- | :--- | :--- |
| `image` | `u8` | the image or sampled image operand, ABSENT for a row that states none |
| `mask` | `u8` | the Image Operands operand, ABSENT for a row that takes none |
| `admits` | `u32` | the Image Operands bits a call may set |
| `one` | `u32` | bits of which a call sets exactly one, 0 for none |
| `exclusive` | `u32` | bits of which a call sets at most one |
| `paired` | `u32` | bits a call sets only with a bit of `pairing` |
| `pairing` | `u32` | the bits a `paired` bit needs |
| `sampled` | `u32` | bits a call sets exactly where the image is multisampled |
| `uncubed` | `u32` | bits a call never sets on a Cube image |
| `constants` | `u32` | bits whose operands must be constants |
| `dims` | `u32` | the Dims the image may have, bit n for the Dim of value n, 0 for any |
| `depth` | `bool` | whether the image must be a depth image, its Depth not 0 |
| `multisampled` | `u8` | whether the image must be multisampled (YES), must not be (NO), or either (EITHER_WAY) |
| `arrayed` | `u8` | whether the image must be arrayed (YES), must not be (NO), or either (EITHER_WAY) |
| `levels` | `u8` | whether the image must have levels of detail to choose, being single-sampled, sampled and of no Buffer or Rect Dim (YES), must have none (NO), or either (EITHER_WAY) |
| `unformatted` | `masc.core.requirement.Id` | the capability a call needs where its image's format is Unknown and its Dim is not SubpassData, NO_CAPABILITY for none |
| `formats` | `u64` | the Image Formats the image may have, bit n for the format of value n, 0 for any |

### Executes

```mach
pub rec Executes {
    models: u32;
    names:  str;
}
```

the execution models an instruction executes in, which the specification states in its prose and the grammar does
not, as the derivatives and the implicit-lod forms execute in Fragment

| Field | Type | |
| :--- | :--- | :--- |
| `models` | `u32` | the models, bit n for the ExecutionModel of value n, 0 for any |
| `names` | `str` | the models as the specification names them, for a refusal to quote |

### Part

```mach
pub rec Part {
    slot:  u8;
    at:    u8;
    name:  str;
    to:    u8;
    from:  u8;
    other: str;
    value: u32;
    word:  str;
}
```

what one operand of the type instruction of a handle slot must be, its operands numbered as that instruction's row
numbers them, as the Rows of the right matrix of a multiply are the Columns of the left. a part is another slot's part,
or one value

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u8` | the row operand whose type it is a part of, RESULT for the result |
| `at` | `u8` | the operand of the slot's type instruction |
| `name` | `str` | that operand as the grammar names it, for a refusal to quote |
| `to` | `u8` | the slot whose type holds the same value, ABSENT where `value` is it |
| `from` | `u8` | the operand of that slot's type instruction |
| `other` | `str` | that operand as the grammar names it, nil for none |
| `value` | `u32` | the value it must be where `to` is ABSENT |
| `word` | `str` | that value as the grammar names it, nil for none |

### Typing

```mach
pub rec Typing {
    row:       u32;
    forms:     *Form;
    count:     u32;
    members:   *Member;
    membered:  u32;
    data:      u8;
    typed:     *Typed;
    types:     u32;
    parts:     *Part;
    parted:    u32;
    present:   Presence;
    composite: *Composite;
    image:     Imaged;
    executes:  Executes;
    withdrawn: str;
}
```

the forms, typed types, type parts and image rules of one row

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row, by its index among the set's rows |
| `forms` | `*Form` | its forms, by slot |
| `count` | `u32` | how many forms |
| `members` | `*Member` | the forms of members of its slots' records, by slot |
| `membered` | `u32` | how many member forms |
| `data` | `u8` | the slot the typed types are, or are the pointee of, RESULT for the result, ABSENT for an untyped row |
| `typed` | `*Typed` | the types it may point to |
| `types` | `u32` | how many types |
| `parts` | `*Part` | what parts of its handle slots' types must be |
| `parted` | `u32` | how many parts |
| `present` | `Presence` | its optional operand an enumerant value brings |
| `composite` | `*Composite` | from which version it takes a composite other than a vector, nil for a row no such rule holds |
| `image` | `Imaged` | what it holds its image and Image Operands to |
| `executes` | `Executes` | the execution models it executes in |
| `withdrawn` | `str` | why no environment admits it, which a refusal quotes, nil where one may |

### Format

```mach
pub rec Format {
    value: u32;
    class: Class;
    bits:  u8;
    lanes: u8;
}
```

the number an image format's texels are read as, which vulkan's image format and type matching states and the
grammar does not: an image of the format reads and writes texels of that class and width, the format storing `lanes`
of their components

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | the format, by its Image Format value |
| `class` | `Class` | FLOAT, SIGNED or UNSIGNED |
| `bits` | `u8` | the width of a texel's component as the instructions read it |
| `lanes` | `u8` | how many components the format stores |

### Encoding

```mach
pub rec Encoding {
    value: u32;
    rows:  *u32;
    count: u32;
    why:   str;
}
```

the instructions that may use an object whose type is or includes a float of one encoding, which an extension's
validation rules state and the grammar does not. the instructions of an extended set are no rows of it, as they are
uses by OpExtInst, which their own set's forms hold

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | the encoding, by its FPEncoding value |
| `rows` | `*u32` | the core rows that may, by their index among the set's rows, sorted |
| `count` | `u32` | how many rows |
| `why` | `str` | the rule, for a refusal to quote |

## Functions

### format_of

```mach
pub fun format_of(at: *Format, len: u32, value: u32) opt[*Format]
```

the format of value `value` among `at`'s `len` formats, sorted by value, none for a format with none, as Unknown

### encoding_of

```mach
pub fun encoding_of(at: *Encoding, len: u32, value: u32) opt[*Encoding]
```

the encoding of value `value` among `at`'s `len` encodings, none for one no rule holds

### encoding_admits

```mach
pub fun encoding_admits(e: *Encoding, row: u32) bool
```

whether the core row at `row` may use an object of encoding `e`

### typed_as

```mach
pub fun typed_as(r: Relation) bool
```

whether relation `r` makes a slot's type the type of the slot it names, an integer's signedness aside

### of

```mach
pub fun of(at: *Typing, len: u32, row: u32) opt[*Typing]
```

the typing of the row at `row` among `at`'s `len` typings, sorted by row, none for a row with none

