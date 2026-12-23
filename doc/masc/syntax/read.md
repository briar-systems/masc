[masc](../README.md) / [syntax](README.md) / **read**

# masc.syntax.read

reading instruction text: the cursor, the refusals, and the operands spelled from their one table

every function here reads at a `syntax.Reader`'s position and moves it
only past what it accepts. registers are read from the register file's
names and aliases through the context's view, and enumerants and
conditions from their enumeration's members, so the parser and the printer
read one table.

Source: [`src/syntax/read.mach`](../../../src/syntax/read.mach)

Uses types from [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.operand`](../core/operand.md), [`masc.core.register`](../core/register.md), [`masc.core.requirement`](../core/requirement.md), [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`word`](#word) | whether `c` continues a word, so a name may not end before it |
| [`is_blank`](#is_blank) | whether `c` is white space between tokens |
| [`hexit`](#hexit) | the value of the hex digit `c`, 16 for a byte that is none |
| [`peek`](#peek) | the byte at the reader's position, 0 at the end of the instruction |
| [`skip`](#skip) | the reader moved past white space |
| [`refuse`](#refuse) | a refusal of `message` at the text from `at` for `len` bytes |
| [`refuse_unmet`](#refuse_unmet) | a refusal at the text from `at` for `len` bytes of what the selection does not admit, which it would have admitted holding `required` |
| [`token`](#token) | the length of the word at `at`, at least one byte when the instruction has one left |
| [`mnemonic_end`](#mnemonic_end) | the end of the mnemonic the text spells from `at`: each of the syntax's prefixes spelled there with the white space after it, then the token that follows, as `lock add` of `lock add eax, 1` |
| [`same`](#same) | whether bytes `a` and `b` read as one under the syntax's case rule |
| [`starts`](#starts) | whether the text at `at` begins with `len` bytes of `text` |
| [`bounded`](#bounded) | whether a name of `len` bytes read at `at`, ending in `last`, ends at a word boundary |
| [`joined`](#joined) | the syntax's variadic text read and passed when the reader's text begins with it, a text of white space alone as any run of white space |
| [`take`](#take) | `text` read and passed when the reader's text begins with it |
| [`register_value`](#register_value) | a register read at the position: the longest name or alias there, refused when `viewed` and the context's view does not admit it |
| [`admit`](#admit) | register `id`, spelled by the `len` bytes at `at`, refused when the context's view does not admit it |
| [`tuples`](#tuples) | whether operand `reg`'s classes in `file` are tuple classes, whose values are spelled by their first members |
| [`tuple_value`](#tuple_value) | a tuple of operand `reg`'s classes read at the position by its first member, the first of the classes holding a tuple that starts there, refused by the register read when no tuple of them does, as an odd x register is refused for a risc-v pair |
| [`register_number`](#register_number) | a register of operand `reg`'s one class read at the position as its number within the class, the decimal digits there, refused when the class holds no register of that number or the context's view does not admit it, as a template hole formatted `number` spells it |
| [`enumeration`](#enumeration) | a value of `e` read by its members' names, a mask as members joined by the syntax's join, or by number after the syntax's number text where `e` admits numbers |
| [`run`](#run) | a run of `n` pool slots, refused with the pool's need noted when it has fewer left |
| [`pool_short`](#pool_short) | the pool noted short of `need` slots |
| [`refused_short`](#refused_short) | the refused alternatives noted short of `need` slots |
| [`push`](#push) | a pool slot holding `value`, for a member of a list or a variadic operand |
| [`spare`](#spare) | whether `len` bytes of literal storage are free past what is taken, the bytes noted short when they are not |
| [`reserve`](#reserve) | `len` bytes of literal storage, for a literal whose bytes the text does not hold as they are |
| [`number`](#number) | an unsigned number: decimal, or hexadecimal, binary or octal after 0x, 0b or 0o, or octal after a leading 0, as `010` is 8, of up to 64 bits, read as its bit pattern |
| [`wide`](#wide) | an unsigned number as `number` reads its spelling, of any width, into the `len` bytes at `out`, least significant first and zero above it, refused when it is malformed or needs more bytes |
| [`name`](#name) | the length of the symbol name at the position, 0 when none starts there |
| [`span`](#span) | the text at `at` for `len` bytes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNEXPECTED` | `str` | `"the text is not expected here"` |  |
| `UNKNOWN_MNEMONIC` | `str` | `"no instruction has this mnemonic"` |  |
| `OTHER_MODE` | `str` | `"the assembler's modes do not read this spelling"` |  |
| `UNKNOWN_REGISTER` | `str` | `"no register has this name"` |  |
| `NOT_A_MEMBER` | `str` | `"the operand admits no such name"` |  |
| `MALFORMED` | `str` | `"the number is malformed"` |  |
| `TOO_WIDE` | `str` | `"the number is wider than the operand's bytes"` |  |
| `EXPECTED` | `str` | `"an operand is expected here"` |  |
| `NOT_FIRST` | `str` | `"the register starts no tuple the operand admits, as an odd register starts no even pair"` |  |

## Functions

### word

```mach
pub fun word(c: u8) bool
```

whether `c` continues a word, so a name may not end before it

### is_blank

```mach
pub fun is_blank(c: u8) bool
```

whether `c` is white space between tokens

### hexit

```mach
pub fun hexit(c: u8) u32
```

the value of the hex digit `c`, 16 for a byte that is none

### peek

```mach
pub fun peek(r: *masc.core.syntax.Reader) u8
```

the byte at the reader's position, 0 at the end of the instruction

### skip

```mach
pub fun skip(r: *masc.core.syntax.Reader)
```

the reader moved past white space

### refuse

```mach
pub fun refuse(r: *masc.core.syntax.Reader, message: str, at: usize, len: usize) masc.core.diagnostic.Diagnostic
```

a refusal of `message` at the text from `at` for `len` bytes

### refuse_unmet

```mach
pub fun refuse_unmet(r: *masc.core.syntax.Reader, required: masc.core.requirement.Requirement, at: usize, len: usize) masc.core.diagnostic.Diagnostic
```

a refusal at the text from `at` for `len` bytes of what the selection does not admit, which it would have admitted holding `required`

### token

```mach
pub fun token(r: *masc.core.syntax.Reader, at: usize) usize
```

the length of the word at `at`, at least one byte when the instruction has one left

### mnemonic_end

```mach
pub fun mnemonic_end(r: *masc.core.syntax.Reader, at: usize) usize
```

the end of the mnemonic the text spells from `at`: each of the syntax's prefixes spelled there with the white space
after it, then the token that follows, as `lock add` of `lock add eax, 1`

### same

```mach
pub fun same(r: *masc.core.syntax.Reader, a: u8, b: u8) bool
```

whether bytes `a` and `b` read as one under the syntax's case rule

### starts

```mach
pub fun starts(r: *masc.core.syntax.Reader, at: usize, text: *u8, len: usize) bool
```

whether the text at `at` begins with `len` bytes of `text`

### bounded

```mach
pub fun bounded(r: *masc.core.syntax.Reader, at: usize, len: usize, last: u8) bool
```

whether a name of `len` bytes read at `at`, ending in `last`, ends at a word boundary

### joined

```mach
pub fun joined(r: *masc.core.syntax.Reader) bool
```

the syntax's variadic text read and passed when the reader's text begins with it, a text of white space alone as
any run of white space

### take

```mach
pub fun take(r: *masc.core.syntax.Reader, text: str) bool
```

`text` read and passed when the reader's text begins with it

### register_value

```mach
pub fun register_value(r: *masc.core.syntax.Reader, viewed: bool) res[masc.core.register.Id, masc.core.diagnostic.Diagnostic]
```

a register read at the position: the longest name or alias there, refused when `viewed` and the context's view does
not admit it. an instruction's register operand reads it with `viewed` false,
since its row admits the register through the view once its operands fit

### admit

```mach
pub fun admit(r: *masc.core.syntax.Reader, id: masc.core.register.Id, at: usize, len: usize) err[masc.core.diagnostic.Diagnostic]
```

register `id`, spelled by the `len` bytes at `at`, refused when the context's view does not admit it

### tuples

```mach
pub fun tuples(file: *masc.core.register.File, reg: *masc.core.operand.Register) bool
```

whether operand `reg`'s classes in `file` are tuple classes, whose values are spelled by their first members

### tuple_value

```mach
pub fun tuple_value(r: *masc.core.syntax.Reader, reg: *masc.core.operand.Register) res[masc.core.register.Id, masc.core.diagnostic.Diagnostic]
```

a tuple of operand `reg`'s classes read at the position by its first member, the first of the classes holding a tuple
that starts there, refused by the register read when no tuple of them does, as an odd x register is refused for a
risc-v pair

### register_number

```mach
pub fun register_number(r: *masc.core.syntax.Reader, reg: *masc.core.operand.Register) res[masc.core.register.Id, masc.core.diagnostic.Diagnostic]
```

a register of operand `reg`'s one class read at the position as its number within the class, the decimal digits
there, refused when the class holds no register of that number or the context's view does not admit it, as a
template hole formatted `number` spells it

### enumeration

```mach
pub fun enumeration(r: *masc.core.syntax.Reader, e: *masc.core.operand.Enumeration) res[u32, masc.core.diagnostic.Diagnostic]
```

a value of `e` read by its members' names, a mask as members joined by the syntax's join, or by number after the
syntax's number text where `e` admits numbers

### run

```mach
pub fun run(r: *masc.core.syntax.Reader, n: u32) res[*masc.core.operand.Value, masc.core.diagnostic.Diagnostic]
```

a run of `n` pool slots, refused with the pool's need noted when it has fewer left

### pool_short

```mach
pub fun pool_short(r: *masc.core.syntax.Reader, need: u64)
```

the pool noted short of `need` slots

### refused_short

```mach
pub fun refused_short(r: *masc.core.syntax.Reader, need: u64)
```

the refused alternatives noted short of `need` slots

### push

```mach
pub fun push(r: *masc.core.syntax.Reader, value: masc.core.operand.Value) res[*masc.core.operand.Value, masc.core.diagnostic.Diagnostic]
```

a pool slot holding `value`, for a member of a list or a variadic operand

### spare

```mach
pub fun spare(r: *masc.core.syntax.Reader, len: usize) bool
```

whether `len` bytes of literal storage are free past what is taken, the bytes noted short when they are not

### reserve

```mach
pub fun reserve(r: *masc.core.syntax.Reader, len: u32) res[*u8, masc.core.diagnostic.Diagnostic]
```

`len` bytes of literal storage, for a literal whose bytes the text does not hold as they are

### number

```mach
pub fun number(r: *masc.core.syntax.Reader) res[i64, masc.core.diagnostic.Diagnostic]
```

an unsigned number: decimal, or hexadecimal, binary or octal after 0x, 0b or 0o, or octal after a
leading 0, as `010` is 8, of up to 64 bits, read as its bit pattern

### wide

```mach
pub fun wide(r: *masc.core.syntax.Reader, out: *u8, len: u32) err[masc.core.diagnostic.Diagnostic]
```

an unsigned number as `number` reads its spelling, of any width, into the `len` bytes at `out`, least significant
first and zero above it, refused when it is malformed or needs more bytes

### name

```mach
pub fun name(r: *masc.core.syntax.Reader) usize
```

the length of the symbol name at the position, 0 when none starts there

### span

```mach
pub fun span(r: *masc.core.syntax.Reader, at: usize, len: usize) View
```

the text at `at` for `len` bytes

