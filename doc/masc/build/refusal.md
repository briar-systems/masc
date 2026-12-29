[masc](../README.md) / [build](README.md) / **refusal**

# masc.build.refusal

why the builder refused a call: the typed refusal and the wording of every defect it names

Source: [`src/build/refusal.mach`](../../../src/build/refusal.mach)

Uses types from [`masc.core.field`](../core/field.md), [`masc.core.state`](../core/state.md), [`masc.core.unmet`](../core/unmet.md).

| Type | | |
| :--- | :--- | :--- |
| [`Mismatch`](#mismatch) | `rec` | an architecture the object's context does not enter |
| [`Detail`](#detail) | `tag` | what a refusal of the builder names beyond its wording, one thing at most |
| [`Refusal`](#refusal) | `rec` | why the builder refused, leaving itself as it was |

| Functions | |
| :--- | :--- |
| [`refuse`](#refuse) | a refusal of wording `message` about no label and naming nothing more |
| [`refused`](#refused) | a failed outcome refused as `refuse` makes it |
| [`about`](#about) | a failed outcome refused with wording `message` about label `label` |
| [`referring`](#referring) | a failed outcome refused with wording `message` about a reference to label `label` |
| [`memory`](#memory) | a refusal because memory ran out, worded field.MEMORY |
| [`starved`](#starved) | the allocator's refusal `r` stands for: mink's, where the object it lays refused storage, and storage exhausted where it is worded field.MEMORY, as the builder keeps no allocator's refusal of its own |
| [`encoding`](#encoding) | a refusal carrying the encoder's refusal `r`, worded as `r` is |
| [`failed`](#failed) | a refusal of mink's object, worded OBJECT |
| [`held`](#held) | whether an allocation succeeded |
| [`about_axis`](#about_axis) | a failed outcome refused with wording `message` about trait axis `x` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ARCH` | `str` | `"the set does not serve this architecture"` |  |
| `SELECTION` | `str` | `"the context is not of the set's extension catalog and state axes"` |  |
| `MODE` | `str` | `"the context does not enter the architecture"` |  |
| `NO_SECTION` | `str` | `"no section is current"` |  |
| `NO_SUCH` | `str` | `"section or label of another builder"` |  |
| `NO_BYTES` | `str` | `"bytes in a section that holds none"` |  |
| `NOT_A_LABEL` | `str` | `"operand names no label of this builder"` |  |
| `NESTED` | `str` | `"list member that is itself a list"` |  |
| `TOO_MANY` | `str` | `"more instructions than an expansion holds"` |  |
| `SPLIT` | `str` | `"symbol whose relocation covers instructions past the sequence it is emitted in"` |  |
| `MARKED` | `str` | `"instruction given a marker other than the one its relocation's span states"` |  |
| `REDEFINED` | `str` | `"label defined twice"` |  |
| `BOUNDARY` | `str` | `"alignment is not a power of two"` |  |
| `NO_FILL` | `str` | `"no fill pattern the selection admits fills the gap"` |  |
| `NO_HIGH` | `str` | `"the low half names an instruction that is itself a low half, so there is no high half to take it from"` | a partner fixup naming the instruction of another partner |
| `RELAXED_ALIGN` | `str` | `"code alignment after an instruction the linker may resize, which the set has no marker to realign"` |  |
| `REALIGN_FORM` | `str` | `"code alignment the linker realigns takes no limit"` |  |
| `SPAN` | `str` | `"alignment span ending at a label not placed after the alignment in its section"` |  |
| `NESTED_SPAN` | `str` | `"alignment span holding another alignment with a span, whose padding would move with the outer's"` |  |
| `NO_DATUM` | `str` | `"the set relocates no datum of this basis and width"` |  |
| `NO_DATUM_KIND` | `str` | `"no specifier of the set's states this relocation kind on a datum of this basis and width under the object's format"` |  |
| `DATUM_RANGE` | `str` | `"datum value out of range of its width"` |  |
| `UNRESOLVED` | `str` | `"fixup names a label neither defined nor exposed"` |  |
| `UNBOUND` | `str` | `"fixup kind has no relocation kind"` |  |
| `LOCAL_ONLY` | `str` | `"fixup kind no format relocates, whose target is no label of the section the assembler measures"` |  |
| `NO_RELOCATION` | `str` | `"relocation kind the object's format does not map for the architecture"` |  |
| `CHAIN` | `str` | `"relaxation grows a step of a longer form"` |  |
| `EXPAND` | `str` | `"longer form refused"` |  |
| `SHRANK` | `str` | `"instruction encodes shorter than the layout reserved"` |  |
| `UNSETTLED` | `str` | `"layout did not settle within its bound of passes"` |  |
| `MISSING_TRAIT` | `str` | `"trait axis the object's format requires that no owner states, as a convention the caller's abi row leaves unstated"` |  |
| `TRAIT_VALUE` | `str` | `"trait stated with a value its axis does not have"` |  |
| `NO_ABI` | `str` | `"object of an architecture with abi rows, built under none"` |  |
| `OTHER_ABI` | `str` | `"abi row of another architecture than the object's"` |  |
| `NO_TRAITS` | `str` | `"object format that encodes no traits for the architecture"` |  |
| `NO_NAMING` | `str` | `"object format that names no sections"` |  |
| `NO_CUT` | `str` | `"object format that converts no objects, so states nowhere a linker may cut them"` |  |
| `DISAGREES` | `str` | `"trait stated with another value than its owner states on the object"` |  |
| `TRAIT_SECTION` | `str` | `"section the object's format holds its traits in, opened apart"` |  |
| `RAISED` | `str` | `"statement other than data in a section the object's format holds its traits in"` |  |
| `RAISE` | `str` | `"section the object's format holds its traits in, whose bytes state no traits it maps"` |  |
| `ACROSS` | `str` | `"difference of labels not both placed in one section"` |  |
| `UNSITED` | `str` | `"a difference of labels in two sections whose subtracted label lies outside the datum's section, or with resizable code between it and the datum and no pair of the set's for it"` |  |
| `APART` | `str` | `"leb128 difference of labels in two atoms of a section the linker may cut at its symbols, which no relocation holds"` |  |
| `NO_PAIR` | `str` | `"the set relocates no difference of this encoding and width across code the linker may resize"` |  |
| `LINES_SYMBOL` | `str` | `"a frame, a bridge, a fallback or a difference names the line table, which is no symbol of the object"` |  |
| `LOCAL_COMMON` | `str` | `"common storage given to a label no other object can see"` |  |
| `UNPLACED` | `str` | `"label equated to a label that is never placed"` |  |
| `LOCAL_FALLBACK` | `str` | `"fallback given to a label no other object can see"` |  |
| `PRIVATE_LOCAL` | `str` | `"local symbol of a label in the private spelling the format's assemblers keep out of the symbol table"` |  |
| `FALLEN` | `str` | `"fallback to a label that is neither placed nor a symbol other objects see"` |  |
| `UNBRIDGED` | `str` | `"bridge naming a label that is neither placed, given a value nor a symbol other objects see"` |  |
| `CYCLE` | `str` | `"labels equated to each other in a cycle"` |  |
| `WIDTH` | `str` | `"integer width outside 1 to 8 bytes, or a width given a leb128"` |  |
| `NEGATIVE` | `str` | `"symbol size measured from a label after its end"` |  |
| `FINISHED` | `str` | `"builder already finished"` |  |
| `UNTAKEN` | `str` | `"object taken before it was finished, or taken twice"` |  |
| `OBJECT` | `str` | `"object refused"` |  |
| `NOTHING_FOLLOWS` | `str` | `"place attached to the next instruction or data, and none follows in its section"` |  |
| `NAMELESS` | `str` | `"source file has no name"` |  |
| `UNNAMED` | `str` | `"weak definition the object's format moves to a default named after the object, in an object given no name, or an empty name given"` |  |
| `OTHER_MODE` | `str` | `"assembler mode of another set, or a value it does not take"` |  |
| `NO_STEM` | `str` | `"label stem empty or longer than a stem holds"` |  |
| `WIDENED` | `str` | `"context of another register file, catalog, axes or stream, or at another value of an axis the object does not switch"` |  |
| `NO_AXIS` | `str` | `"trait of an axis the architecture does not have"` |  |
| `OWNED` | `str` | `"trait the set derives from the views the object is written under, which the source does not state"` |  |
| `UNWRITTEN` | `str` | `"trait the set leaves unstated on every object, as its reference does, which the source does not state"` |  |
| `ABI_LATE` | `str` | `"abi row named twice, or after the source stated a trait"` |  |
| `CT_OPEN` | `str` | `"constant-time range begun inside another, or ended where none is begun"` |  |
| `CT_SPLIT` | `str` | `"constant-time range that ends in another section than it begins, or is never ended"` |  |
| `NO_HINT` | `str` | `"linker hint in a format or on an architecture whose objects state none"` |  |
| `HINT_PLACES` | `str` | `"linker hint of more or fewer instructions than its kind names"` |  |
| `HINT_PLACE` | `str` | `"linker hint naming a label no section of the object holds"` |  |
| `NO_REGION` | `str` | `"data region in a format whose objects state none"` |  |
| `REGION_OPEN` | `str` | `"data region begun inside another, or ended where none is begun"` |  |
| `REGION_SPLIT` | `str` | `"data region that ends in another section than it begins, or is never ended"` |  |
| `REGION_LONG` | `str` | `"data region of more than 65535 bytes, the most its format states"` |  |
| `FRAME_OPEN` | `str` | `"frame begun inside another, or a rule or end where none is begun"` |  |
| `FRAME_SPLIT` | `str` | `"frame that ends in another section than it begins, or is never ended"` |  |
| `FRAME_SYMBOL` | `str` | `"frame whose function, personality or language data is an exposed label with no symbol of the object"` |  |
| `NO_FRAME` | `str` | `"frame of an architecture the set states no starting frame for"` |  |
| `EPILOGUE_OPEN` | `str` | `"epilogue begun inside another or where no frame is open, ended where none is begun, or a frame ended inside one"` |  |
| `EPILOGUE_RULE` | `str` | `` "epilogue mark stated as a rule, which `cfi_epilogue_begin` and `cfi_epilogue_end` state" `` |  |
| `NO_SIGNING` | `str` | `"rule that flips whether the return address is signed, which the architecture's call frame table does not state"` |  |
| `BEHIND` | `str` | `"frame rule or end before a statement an earlier rule of the frame takes effect at, as one between an epilogue's end and its return"` |  |
| `NOT_REMEMBERED` | `str` | `"frame state restored where none is remembered"` |  |
| `CFA_SCALES` | `str` | `"canonical frame address register or offset changed alone while its offset scales"` |  |
| `STARTED` | `str` | `"starting section named twice, or opened apart"` |  |
| `NOT_THREAD` | `str` | `"symbol a thread-local relocation names, stated as a type other than thread-local"` |  |
| `STREAMED` | `str` | `"object context already in a stream"` |  |
| `REGROUPED` | `str` | `"section put in a group twice"` |  |
| `SIGNATURE` | `str` | `"section group with an empty signature"` |  |
| `RULED` | `str` | `"comdat group whose sections keep a copy by two rules"` |  |
| `LONE` | `str` | `"section its own symbol cannot lead under this selection, of this kind in this format"` |  |
| `LED` | `str` | `"symbol placed in a section whose own symbol leads its selection, which it would lead instead"` |  |
| `NO_COPIES` | `str` | `"copy of a merged definition in a format that holds none"` |  |
| `UNCUT` | `str` | `"file cut at its symbols in a format that cuts none so"` |  |
| `NO_ENTRY` | `str` | `"alternate entry in a format whose files are not cut at their symbols"` |  |
| `ENTERED_LATE` | `str` | `"alternate entry stated after the symbol is defined"` |  |
| `ENTRY_STARTS` | `str` | `"alternate entry placed where a symbol must start an atom of its own"` |  |
| `ENTRY_PLACED` | `str` | `"alternate entry at no place in a section"` |  |
| `NO_RETAIN` | `str` | `"symbol kept unreferenced in a format that keeps only sections so"` |  |
| `NO_MARK` | `str` | `"symbol marked in a way the format has no bits for"` |  |
| `MARK_DEFINITION` | `str` | `"mark of a definition other objects see on a symbol that is none"` |  |
| `PRIVATE_RETAIN` | `str` | `"private label kept unreferenced, which is no symbol of the object"` |  |
| `NO_RELEASE` | `str` | `"system version in a format that states none"` |  |
| `VERSION_ZERO` | `str` | `"version whose major number is zero, which no directive states"` |  |
| `REORDERED` | `str` | `"section given a link order twice"` |  |
| `ORDER` | `str` | `"section ordered after itself or after one the object holds no section for"` |  |
| `RELOCATED_PAST` | `str` | `"relocation stated past its section's end, or at a label of another section"` |  |
| `STATED_TWICE` | `str` | `"trait an instruction states that an earlier instruction stated"` |  |
| `STATED_VALUE` | `str` | `"operand an instruction states a trait or fact by that holds no value it maps"` |  |

## Types

### Mismatch

```mach
pub rec Mismatch {
    arch:  str;
    unmet: masc.core.unmet.Unmet;
}
```

an architecture the object's context does not enter

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `str` | the architecture asked for |
| `unmet` | `masc.core.unmet.Unmet` | what of the requirement it enters the context lacks |

### Detail

```mach
pub tag Detail: u8 {
    none;
    encode: masc.core.field.Refusal;
    object: mink.base.fail.Fail;
    mode:   Mismatch;
    axis:   *mink.catalog.trait.Axis;
    view:   *masc.core.state.Context;
    label:  u32;
}
```

what a refusal of the builder names beyond its wording, one thing at most

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing |
| `encode` | `masc.core.field.Refusal` | the encoder's refusal, when an encode was refused |
| `object` | `mink.base.fail.Fail` | mink's failure, when the object refused |
| `mode` | `Mismatch` | the architecture and what of its entry the object's context lacks, when it does not enter it |
| `axis` | `*mink.catalog.trait.Axis` | the trait axis, when a trait was refused or no one states one |
| `view` | `*masc.core.state.Context` | the context the object's code was written under that a convention does not admit, when it is not the object's own |
| `label` | `u32` | a second label the refusal is about, as the span label of a span alignment within the span of another |

### Refusal

```mach
pub rec Refusal {
    message: str;
    label:   u32;
    refers:  bool;
    detail:  Detail;
    at:      opt[mink.model.object.Place];
}
```

why the builder refused, leaving itself as it was

| Field | Type | |
| :--- | :--- | :--- |
| `message` | `str` | what was refused, one of the wordings above, field.MEMORY or the cited reason of a convention the object's context is not admitted by |
| `label` | `u32` | the label it is about, operand.NO_SYMBOL for none |
| `refers` | `bool` | whether it is about a reference to the label, and not about the label itself |
| `detail` | `Detail` | what the refusal names beyond its wording |
| `at` | `opt[mink.model.object.Place]` | where in the laid out object the instruction or datum stands that layout refused to encode, or the field whose relocation it refused, which `place_of` measures the caller's labels against, none for every other refusal |

## Functions

### refuse

```mach
pub fun refuse(message: str) Refusal
```

a refusal of wording `message` about no label and naming nothing more

| Parameter | |
| :--- | :--- |
| `message` | the wording |
| **returns** | the refusal |

### refused

```mach
pub fun refused(message: str) err[Refusal]
```

a failed outcome refused as `refuse` makes it

| Parameter | |
| :--- | :--- |
| `message` | the wording |
| **returns** | the error holding the refusal |

### about

```mach
pub fun about(message: str, label: u32) err[Refusal]
```

a failed outcome refused with wording `message` about label `label`

| Parameter | |
| :--- | :--- |
| `message` | the wording |
| `label` | the label it is about, operand.NO_SYMBOL for none |
| **returns** | the error holding the refusal |

### referring

```mach
pub fun referring(message: str, label: u32) err[Refusal]
```

a failed outcome refused with wording `message` about a reference to label `label`

| Parameter | |
| :--- | :--- |
| `message` | the wording |
| `label` | the label referred to, operand.NO_SYMBOL for none |
| **returns** | the error holding the refusal |

### memory

```mach
pub fun memory() Refusal
```

a refusal because memory ran out, worded field.MEMORY

| Parameter | |
| :--- | :--- |
| **returns** | the refusal |

### starved

```mach
pub fun starved(r: Refusal) opt[std.allocator.Error]
```

the allocator's refusal `r` stands for: mink's, where the object it lays refused storage,
and storage exhausted where it is worded field.MEMORY, as the builder keeps no allocator's
refusal of its own. none for any other

| Parameter | |
| :--- | :--- |
| `r` | the refusal |
| **returns** | the allocator's refusal, none for a refusal of anything else |

### encoding

```mach
pub fun encoding(r: masc.core.field.Refusal) Refusal
```

a refusal carrying the encoder's refusal `r`, worded as `r` is

| Parameter | |
| :--- | :--- |
| `r` | the encoder's refusal |
| **returns** | the refusal, its detail holding `r` |

### failed

```mach
pub fun failed(f: mink.base.fail.Fail) Refusal
```

a refusal of mink's object, worded OBJECT

| Parameter | |
| :--- | :--- |
| `f` | mink's failure |
| **returns** | the refusal, its detail holding `f` |

### held

```mach
pub fun held(r: res[usize, std.allocator.Error]) bool
```

whether an allocation succeeded

| Parameter | |
| :--- | :--- |
| `r` | the outcome of a vector's reserve or push |
| **returns** | true when it holds a value, false when memory ran out |

### about_axis

```mach
pub fun about_axis(message: str, x: *mink.catalog.trait.Axis) err[Refusal]
```

a failed outcome refused with wording `message` about trait axis `x`

| Parameter | |
| :--- | :--- |
| `message` | the wording |
| `x` | the axis, which the refusal's detail holds |
| **returns** | the error holding the refusal |

