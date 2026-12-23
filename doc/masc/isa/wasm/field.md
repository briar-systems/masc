[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **field**

# masc.isa.wasm.field

the wasm field kinds: the opcode, LEB128 integers, the memarg, the block type and the vectors

a wasm instruction is its opcode, a byte or a prefix byte and its index's u32, and then its immediates in order,
each read whole with no length before it, so an instruction's length is how far its fields read (`leb`). an index
is an unsigned LEB128, an integer constant and a heap type a signed one, a float its bytes little-endian and a vector
its count and its members. an optional index the text leaves out is 0 in the binary, and decode places none for a 0,
so its printing leaves it out again: a pair of indices, as memory.copy's, is none only when both are 0.

a memarg is its flags, the alignment's log2 with bit 6 set when a memory index other than 0 follows, and its offset,
an unsigned LEB128 of the address type of the memory it names, which the stream knows (`masc.isa.wasm.stream`): a
64-bit offset under memory64. the alignment is stated in bytes, as the text spells it, and decode places none for
the natural one and a 0 offset. a memory index other than 0 needs multimemory, a table index other than 0
reference types, and a block type by type index multivalue, which their kinds admit. a value type is a byte of the types the set names, or 0x63 or 0x64 and a heap
type's s33, held in one immediate as the byte in its low eight bits and the heap type above them. a value type and
a heap type are admitted by the features their type requires (`gen_row.TYPE_NAMES_REQUIRES` and
`HEAP_NAMES_REQUIRES`), and a reference to a type index or a non-null reference by function-references, on encode
and on decode alike.

a symbol in place of an index, a constant or a memarg's offset is written as the zero of its fixup kind's site,
padded to the bytes the site's width takes, and its fixup recorded at the site's first byte in the kind's form at the
field's width (`masc.isa.wasm.fixup`): an index's and a block type's type index as a 32-bit unsigned site, a constant
as a signed one of its width and an offset as an unsigned one of its memory's address width. a symbolic table index
needs reference types, as a padded one is no reserved byte. decode reads a padded number as its value.

Source: [`src/isa/wasm/field.mach`](../../../../src/isa/wasm/field.mach)

Uses types from [`masc.core.field`](../../core/field.md), [`masc.core.requirement`](../../core/requirement.md), [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`index_admit`](#index_admit) | index `index` of space `space` admitted under `ctx`: a memory's other than 0 by multimemory and a table's by reference types, every other index by nothing |
| [`heap_admit`](#heap_admit) | heap type `heap` admitted under `ctx`: an abstract one by the features its type requires, a type index by function-references, refused for an s33 that is neither |
| [`valtype_admit`](#valtype_admit) | value type `v` admitted under `ctx`: its byte by the features its type requires, a reference by its heap type's and a non-null one by function-references too, refused for a byte the set names no type by |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ALIGNMENT` | `str` | `"alignment is no power of two up to the access's natural one"` |  |
| `FLAGS` | `str` | `"memarg flags hold bits past the alignment and the memory index"` |  |
| `UNSTREAMED` | `str` | `"memarg's memory read with no stream"` |  |
| `NO_MEMORY` | `str` | `"memarg names a memory the stream does not hold"` |  |
| `NO_TYPE` | `str` | `"byte is no value type"` |  |
| `NO_HEAP` | `str` | `"s33 is no heap type, neither an abstract one nor a type index"` |  |
| `BLOCKTYPE` | `str` | `"block type holds other than one value type or one type index"` |  |
| `NO_TARGET` | `str` | `"br_table names no default label"` |  |
| `CATCH` | `str` | `"catch clause's tag present where its kind names none, or absent where it names one"` |  |
| `NO_OPCODE` | `str` | `"opcode field names an operand"` |  |
| `UNSITED` | `str` | `"symbol's fixup kind relocates no field of this encoding and width"` |  |
| `REF_NULL` | `u8` | `0x63` | the reference type bytes, a heap type after them |
| `REF` | `u8` | `0x64` |  |
| `EMPTY` | `u8` | `0x40` | the empty block type's byte |
| `MULTIMEMORY` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a memory index other than 0 needs |
| `TABLES` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a table index other than 0 needs, where wasm 1.0 holds one table and its index a reserved 0 byte (changes, release 2.0, reference types: multiple tables) |
| `TYPED` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a reference to a type index, or a non-null reference, needs (changes, release 3.0, typeful references) |
| `MULTIVALUE` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a block type by type index needs |
| `OPCODE_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `ULEB_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `SLEB_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `MEMARG_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `BLOCKTYPE_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `TARGETS_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `CATCHES_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `VALTYPES_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `BYTES_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `HEAPTYPE_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `TABLE` | `masc.core.field.Table` | `field.Table{...}` | the wasm field table, each kind at its index in `masc.isa.wasm.kind`, its units little-endian |

## Functions

### index_admit

```mach
pub fun index_admit(ctx: *masc.core.state.Context, space: u16, index: u64, at: usize) err[masc.core.field.Refusal]
```

index `index` of space `space` admitted under `ctx`: a memory's other than 0 by multimemory and a table's by
reference types, every other index by nothing

### heap_admit

```mach
pub fun heap_admit(ctx: *masc.core.state.Context, heap: i64, op: u8, at: usize) err[masc.core.field.Refusal]
```

heap type `heap` admitted under `ctx`: an abstract one by the features its type requires, a type index by
function-references, refused for an s33 that is neither

### valtype_admit

```mach
pub fun valtype_admit(ctx: *masc.core.state.Context, v: i64, op: u8, at: usize) err[masc.core.field.Refusal]
```

value type `v` admitted under `ctx`: its byte by the features its type requires, a reference by its heap type's and
a non-null one by function-references too, refused for a byte the set names no type by

