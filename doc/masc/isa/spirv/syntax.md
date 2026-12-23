[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **syntax**

# masc.isa.spirv.syntax

the spir-v assembly syntax

every row's template and the index by mnemonic are generated from the core grammar (gen_syntax): an instruction is
its opname and its operands in order, the result it defines bound before it as `%r = OpTypeInt 32 0`, an optional
operand written only when present, a mask's members joined by `|`, an enumerant's params after it, an operation of
OpSpecConstantOp after its result type and an extended instruction after its set. what is written here is how its
values are spelled: an id `%` and its number or a name, a string between double quotes, which a backslash escapes
within, an integer in decimal, after 0x or after a leading 0 in octal, and a float in decimal or as a hex float with
its `p` exponent, with no expressions, so `7 %5` is two operands. mnemonics and names read with their case.

a float literal is rounded once to its type's encoding by `masc.syntax.float.float_bits`, the one rounding every float
text of masc takes, a typed one's encoding the one its OpTypeFloat states, bfloat16 and ocp float8 e4m3 and e5m2 by
its FPEncoding, and a LiteralFloat immediate binary32. infinity and nan are spelled only as hex floats whose exponent
is one past the format's largest, its field all ones and the fraction the hex digits', so a decimal that rounds past
the largest finite value is refused, as are `inf` and `nan`. e4m3, which has no infinity, holds finite values at its
field of all ones, and a value that rounds past its largest finite one, a hex float past it included, is its one
nan, as ocp float8 rounds an overflow, which prints as a hex float one past the largest exponent of e4m3 widened
by an exponent bit. floats print a zero or a normal binary32 or binary64 by `%.9g` and `%.17g` of `std.format`, which
read back to their bits, and every other, binary16 always, as a hex float, a subnormal normalized and the fraction's
trailing zero digits left out.

a source names an id by its number or by a name, which the stream gives, at its first sight, the lowest id no number
of the text spells and no name took. the printer writes every id by its number, so its text reads back to the same
ids.

Source: [`src/isa/spirv/syntax.mach`](../../../../src/isa/spirv/syntax.mach)

Uses types from [`masc.core.syntax`](../../core/syntax.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_ID` | `str` | `` "expected an id, `%` and a number or a name" `` |  |
| `UNNAMED` | `str` | `"an id is named only within a module's stream"` |  |
| `NO_BINDING` | `str` | `` "expected `=` after the result id" `` |  |
| `UNCLOSED` | `str` | `"string not closed"` |  |
| `NO_STRING` | `str` | `"expected a string between double quotes"` |  |
| `TYPED` | `str` | `"a literal of no type, which spir-v spells only as a string or by its type"` |  |
| `UNTYPED` | `str` | `"a typed literal whose type is no scalar type the stream holds"` |  |
| `UNROUNDED` | `str` | `"a float literal of a type masc cannot round to. the encodings are binary16, binary32, binary64, bfloat16, and float8 e4m3 or e5m2"` |  |
| `OVERFLOWED` | `str` | `"a decimal float past its type's largest finite value, which spir-v spells only as a hex float"` |  |
| `WIDE` | `str` | `"a typed literal wider than 64 bits"` |  |
| `NEGATIVE` | `str` | `"a negative number in an unsigned literal"` |  |
| `UNFIT` | `str` | `"an integer that does not fit its type"` |  |
| `EXTENDED` | `str` | `"a literal whose words do not extend its type's bits as its type does"` |  |
| `SYNTAX` | `masc.core.syntax.Syntax` | `core_syntax.Syntax{...}` | the syntax |

