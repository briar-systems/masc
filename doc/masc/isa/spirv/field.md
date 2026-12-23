[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **field**

# masc.isa.spirv.field

the spir-v field kinds: the lead word, whole operands, the set operand and fixed words

a spir-v instruction is words: its lead holds the opcode in its low half and the word count in its high, and each
operand follows whole, an id or a 32-bit literal a word, a string its bytes and a nul padded to a word with nuls, a
context-dependent literal the whole words its type's width takes, an enumerant its value and then each param it
takes, a pair its members in order. an optional operand is present exactly when words remain, and a variadic one
takes every word left. the lead's count is the instruction's length once every operand is written, and decode reads
it first and declares the instruction's end by it, so no operand reads past it.

a literal whose width its type states takes it from the stream: the width of the scalar type its `width_of`
operand's id is, or names the value of, which the stream's state knows once that type is defined. an extended
instruction's set operand is an id the stream's imports space names the row's set by.

Source: [`src/isa/spirv/field.mach`](../../../../src/isa/spirv/field.mach)

Uses types from [`masc.core.field`](../../core/field.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COUNT` | `str` | `"instruction longer than its word count holds"` |  |
| `PADDING` | `str` | `"string padded with other than nul bytes"` |  |
| `UNTERMINATED` | `str` | `"string holds no nul before the instruction ends"` |  |
| `UNSIZED` | `str` | `"literal's width names an id of no scalar type the stream has defined"` |  |
| `UNSTREAMED` | `str` | `"literal's width or set read with no stream"` |  |
| `OTHER_SET` | `str` | `"set operand names no import of the row's set"` |  |
| `ORDER` | `str` | `"optional operand absent before an operand that is present"` |  |
| `NO_LEAD` | `str` | `"lead word names an operand"` |  |
| `NO_SET` | `str` | `"set field names no id operand or no set"` |  |
| `LEAD_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `OPERAND_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `EXTSET_KIND` | `masc.core.field.Kind` | `field.Kind{...}` |  |
| `TABLE` | `masc.core.field.Table` | `field.Table{...}` | the spir-v field table, each kind at its index in `masc.isa.spirv.kind`, its words little-endian as a module of magic 0x07230203 read in its own order holds them |

