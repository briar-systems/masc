[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **kind**

# masc.isa.wasm.kind

the wasm field kinds by their index in the set's field table, its index spaces and its catch kinds

the generated rows name each field's kind and each index operand's space by these, and `masc.isa.wasm.field` holds
the table the indices point into, so the rows depend on no kind's code. a row's structure is its effect's
(`effect.Structure`).

Source: [`src/isa/wasm/kind.mach`](../../../../src/isa/wasm/kind.mach)

Uses types from [`masc.core.operand`](../../core/operand.md).

| Functions | |
| :--- | :--- |
| [`tagged`](#tagged) | whether a catch of kind `kind` names a tag |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPCODE` | `u16` | `0` | the kind of the opcode: a byte, or a prefix byte (the field's param) and its index's u32 (the field's fixed bits) |
| `ULEB` | `u16` | `1` | the kind of an index, an unsigned LEB128 of the param's low byte of bits |
| `SLEB` | `u16` | `2` | the kind of a signed LEB128 of the param's bits, an integer constant or a heap type's s33 |
| `MEMARG` | `u16` | `3` | the kind of a memarg over three operands from the field's: the memory index, the offset and the alignment in bytes |
| `BLOCKTYPE` | `u16` | `4` | the kind of a block type, a group of a value type or a type index, the empty type none |
| `TARGETS` | `u16` | `5` | the kind of br_table's targets, a vector of label indices and the default after them |
| `CATCHES` | `u16` | `6` | the kind of a try_table's catch clauses, a vector of catches |
| `VALTYPES` | `u16` | `7` | the kind of select's value types, a vector of value types |
| `BYTES` | `u16` | `8` | the kind of bytes written whole, as many as the param, as a v128 or a shuffle's lanes |
| `UNIT` | `u16` | `9` | the kind of a fixed-width unit, a float's bits, a lane or a reserved byte |
| `HEAPTYPE` | `u16` | `10` | the kind of a heap type, the s33 of an abstract one or a type index, as ref.null takes |
| `TYPES` | `u16` | `0` | the index spaces, of a module's definitions and of a function's locals and labels |
| `FUNCS` | `u16` | `1` |  |
| `TABLES` | `u16` | `2` |  |
| `MEMORIES` | `u16` | `3` |  |
| `GLOBALS` | `u16` | `4` |  |
| `LOCALS` | `u16` | `5` |  |
| `TAGS` | `u16` | `6` |  |
| `DATAS` | `u16` | `7` |  |
| `ELEMS` | `u16` | `8` |  |
| `LABELS` | `u16` | `9` |  |
| `SPACES` | `u16` | `10` |  |
| `CATCH` | `u32` | `0` |  |
| `CATCH_REF` | `u32` | `1` |  |
| `CATCH_ALL` | `u32` | `2` |  |
| `CATCH_ALL_REF` | `u32` | `3` |  |
| `CATCH_KINDS` | `masc.core.operand.Enumeration` | `operand.Enumeration{...}` |  |

## Functions

### tagged

```mach
pub fun tagged(kind: u32) bool
```

whether a catch of kind `kind` names a tag

