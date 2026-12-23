[masc](../README.md) / [syntax](README.md) / **parse**

# masc.syntax.parse

the instruction parser: instruction text read into an encoded instruction value

the parser finds the candidates for the text's mnemonic in the syntax's
index and tries them in row order, a row's template and then each alias of
that row, the order of the encoder's preference, and takes the first whose
text matches and whose values the row admits under the selection. an alias
resolves to its base row's value. most candidates refuse the text for the
registers and punctuation it starts with, so those are weighed against each
template first, each register read once, and a candidate they rule out is
passed over unread. when no candidate takes the text, every one is read, and
the refusal is the one of the candidate that read it whole, or else of the
one that read furthest, at its column.

Source: [`src/syntax/parse.mach`](../../../src/syntax/parse.mach)

Uses types from [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.inst`](../core/inst.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.source`](../core/source.md), [`masc.core.syntax`](../core/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Taken`](#taken) | `rec` | a format of a source dialect's instruction directive that took a text, and the instruction it states |

| Functions | |
| :--- | :--- |
| [`value`](#value) | one value of `desc` read at the reader's position by the syntax's tables and hooks, as a raw encoding of a directive is read alone, the reader advanced past it |
| [`instruction`](#instruction) | the instruction at the reader's text, read in its syntax |
| [`format`](#format) | the text at the reader read by whichever one of `formats` takes it whole, as risc-v's `.insn` reads what follows it, the formats tried in order and those whose name the text does not start with passed over |
| [`statement`](#statement) | the statement at the reader's text, read in its syntax: what the syntax's statement hook reads around it, then the instructions of a sequence spelling, or one instruction |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNKNOWN_FORMAT` | `str` | `"the directive states no such instruction format"` | the refusal of an instruction directive's text that starts with the name of none of its formats |
| `UNBOUND` | `str` | `"the statement binds the instruction's result to no name"` | the refusals of a row whose result the statement does not bind, and of a bound result no operand of the row takes |
| `UNTAKEN` | `str` | `"the instruction takes the bound result as no operand"` |  |
| `REPEATED` | `str` | `"the operand is written again with another value"` | the refusal of an operand the template writes again, spelled with another value than where it was first written |
| `DERIVED` | `str` | `"the operand is spelled as other than the value its derivation gives"` | the refusal of a derived spelling, as casp's `<X(s+1)>`, that reads other than the value its derivation gives |
| `SPLIT` | `str` | `"the name stands for an address where the operand is no address"` | a name standing for an address read where the template spells a whole operand, which is no address |
| `MODIFIED` | `str` | `"the name stands for an address the template modifies"` | a name standing for an address where the template modifies it, as sve's `mul vl` scales its offset |
| `AMBIGUOUS_SIZE` | `str` | `"the operand states no size, and more than one size reads it"` | an operand written with no size that rows of more than one size read the text by |

## Types

### Taken

```mach
pub rec Taken {
    format: *masc.core.source.Format;
    inst:   masc.core.inst.Inst;
}
```

a format of a source dialect's instruction directive that took a text, and the instruction it states

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*masc.core.source.Format` | the format |
| `inst` | `masc.core.inst.Inst` | its row and values, the values in the reader's pool |

## Functions

### value

```mach
pub fun value(r: *masc.core.syntax.Reader, desc: *masc.core.operand.Operand, out: *masc.core.operand.Value) err[masc.core.diagnostic.Diagnostic]
```

one value of `desc` read at the reader's position by the syntax's tables and hooks, as a raw encoding of a directive
is read alone, the reader advanced past it

### instruction

```mach
pub fun instruction(rd: *masc.core.syntax.Reader) res[masc.core.inst.Inst, masc.core.diagnostic.Diagnostic]
```

the instruction at the reader's text, read in its syntax

| Parameter | |
| :--- | :--- |
| `rd` | the reader over the instruction's text, its pool holding the values first and then list members |
| **returns** | the instruction, its values in the pool, or the refusal at its column |

### format

```mach
pub fun format(rd: *masc.core.syntax.Reader, formats: masc.core.source.Formats) res[Taken, masc.core.diagnostic.Diagnostic]
```

the text at the reader read by whichever one of `formats` takes it whole, as risc-v's `.insn` reads what follows it,
the formats tried in order and those whose name the text does not start with passed over

| Parameter | |
| :--- | :--- |
| `rd` | the reader over the directive's operands, its pool holding the values first and then list members |
| **returns** | the format and the instruction it states, or the refusal of the format that read furthest |

### statement

```mach
pub fun statement(rd: *masc.core.syntax.Reader, out: *masc.core.relax.Expansion) err[masc.core.diagnostic.Diagnostic]
```

the statement at the reader's text, read in its syntax: what the syntax's statement hook reads around it, then the
instructions of a sequence spelling, or one instruction

| Parameter | |
| :--- | :--- |
| `rd` | the reader over the statement's text, its pool holding list members. the hook's text is passed, so the instruction starts after it, and the result it binds is left in `bound` |
| `out` | the instructions read, in order |
| **returns** | ok, or the refusal at its column |

