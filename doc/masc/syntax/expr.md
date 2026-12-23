[masc](../README.md) / [syntax](README.md) / **expr**

# masc.syntax.expr

operand expressions over constants and symbols, under the syntax's specifiers

an expression is terms joined by binary operators at their precedences
(OPERATORS), with unary `-`, `+`, `~` and `!` and parentheses. a term is a
number, a character, a name, a numbered label's reference as `1b` or `1f`,
or a specifier. a name resolves through the caller's symbols to a constant,
a symbol, or what a name equated to symbols stands for. every operator
folds constants, and only `+` and `-` take a symbol: a symbol plus or less
a constant, or the difference of two symbols, which the caller measures,
since only its layout knows it. a specifier gives the symbol its fixup kind,
by the specifier row for the fixup kind the operand takes by default, and
folds a constant when its row says how. comparisons are -1 when they hold
and 0 when they do not.

Source: [`src/syntax/expr.mach`](../../../src/syntax/expr.mach)

Uses types from [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.field`](../core/field.md), [`masc.core.operand`](../core/operand.md), [`masc.core.syntax`](../core/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Difference`](#difference) | `rec` | the difference of two symbols plus a constant, which only the caller's layout measures |
| [`Expr`](#expr) | `tag` | an operand expression, evaluated |

| Functions | |
| :--- | :--- |
| [`wrapped`](#wrapped) | whether the text at `at` opens with a specifier that wraps what follows it, as `%lo(` or `:lo12:` |
| [`unary`](#unary) | a unary operator and its operand, or a term, as a syntax reads one term of an expression it joins itself, as x86's displacement beside an address's registers |
| [`parse`](#parse) | an expression read at the position, for an operand whose default fixup kind is `fixup` |
| [`print_symbol`](#print_symbol) | the symbol `s` written for operand `op`, whose default fixup kind is `fixup`, under the specifier spelling its kind, the text's format's own before one of every format |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TWO_SYMBOLS` | `str` | `"expression names two symbols"` |  |
| `NEGATED` | `str` | `"a symbol cannot be subtracted"` |  |
| `NOT_ADMITTED` | `str` | `"the operand does not admit the specifier"` |  |
| `CONSTANT` | `str` | `"the specifier takes no constant"` |  |
| `TWO_SPECIFIERS` | `str` | `"the symbol is given two specifiers"` |  |
| `NO_SYMBOLS` | `str` | `"no symbols are known here"` |  |
| `NOT_CONSTANT` | `str` | `"the operator applies only to constants"` |  |
| `SPECIFIED` | `str` | `"a symbol under a specifier takes no other symbol"` |  |
| `DIVIDE` | `str` | `"the expression divides by zero"` |  |
| `SHIFT` | `str` | `"the shift count is out of range"` |  |
| `UNCLOSED` | `str` | `"the parenthesis is not closed"` |  |
| `CHARACTER` | `str` | `"the character is malformed"` |  |
| `DIFFERENCE` | `str` | `"a difference of symbols is not an instruction operand"` |  |
| `UNQUOTED` | `str` | `"the quoted name is not closed"` |  |
| `ESCAPE` | `str` | `"the quoted name escapes a byte other than a quote or a backslash"` |  |
| `NESTED` | `str` | `"the expression is nested too deeply"` |  |
| `DEPTH` | `u32` | `256` | the most unary operators and parentheses a term is nested in, which bounds the reader's recursion on a thread of any common stack size |
| `IMMEDIATE` | `masc.core.syntax.Hook` | `core_syntax.Hook{...}` | immediates and relative targets as expressions: integers in decimal, an unsigned 64-bit one never negative, a float as its bit pattern in hexadecimal, and symbols under the syntax's specifiers |

## Types

### Difference

```mach
pub rec Difference {
    plus:   u32;
    minus:  u32;
    addend: i64;
}
```

the difference of two symbols plus a constant, which only the caller's layout measures

| Field | Type | |
| :--- | :--- | :--- |
| `plus` | `u32` | the symbol added |
| `minus` | `u32` | the symbol subtracted, never `plus` |
| `addend` | `i64` | the constant added |

### Expr

```mach
pub tag Expr: u8 {
    constant:   i64;
    symbol:     masc.core.operand.Symbol;
    difference: Difference;
}
```

an operand expression, evaluated

| Case | Payload | |
| :--- | :--- | :--- |
| `constant` | `i64` | an absolute value |
| `symbol` | `masc.core.operand.Symbol` | a symbol plus an addend, its fixup kind operand.NO_FIXUP for the operand's default |
| `difference` | `Difference` | two symbols' difference plus an addend |

## Functions

### wrapped

```mach
pub fun wrapped(r: *masc.core.syntax.Reader, at: usize) bool
```

whether the text at `at` opens with a specifier that wraps what follows it, as `%lo(` or `:lo12:`

### unary

```mach
pub fun unary(r: *masc.core.syntax.Reader, fixup: masc.core.operand.FixupKind) res[Expr, masc.core.diagnostic.Diagnostic]
```

a unary operator and its operand, or a term, as a syntax reads one term of an expression it joins itself, as x86's
displacement beside an address's registers

### parse

```mach
pub fun parse(r: *masc.core.syntax.Reader, fixup: masc.core.operand.FixupKind) res[Expr, masc.core.diagnostic.Diagnostic]
```

an expression read at the position, for an operand whose default fixup kind is `fixup`

### print_symbol

```mach
pub fun print_symbol(w: *masc.core.syntax.Writer, s: masc.core.operand.Symbol, fixup: masc.core.operand.FixupKind, op: u8) err[masc.core.field.Refusal]
```

the symbol `s` written for operand `op`, whose default fixup kind is `fixup`, under the specifier spelling its kind,
the text's format's own before one of every format. a symbol of the operand's own kind is written bare, but where the
syntax reads it there only under a specifier (`core_syntax.takes_specifier`), as risc-v's `%lo` and mach-o's `@PAGE`,
which states nothing a bare symbol would

