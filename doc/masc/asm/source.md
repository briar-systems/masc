[masc](../README.md) / [asm](README.md) / **source**

# masc.asm.source

the statement model of assembly source: tokens, statements and the feeds that hand them on

source text is a run of statements. a statement is a label, as `f:` or a
numbered `1:`, a directive, whose head starts with a dot, or an
instruction, and a line holds any number of them: labels come before what
follows them on the line, and the set's separator ends a statement within
one. a comment runs from the set's comment marker to its line's end, or
from `/*` to `*/`, and is blank wherever it stands: inside a statement it
ends nothing, so a statement whose block comment spans lines goes on after
it. every token carries its line and column.

statements reach the assembler through a feed, which hands on one at a
time. the lexer is the feed of a text, and a layer that rewrites the
stream, as macros and conditional assembly do, is a feed over another
feed, so the assembler reads expansions as it reads source. a statement's
text need not be the file's: a block comment in it reads as blank, and an
expansion's tokens are positioned in its definition, and its site is where
the file being assembled states it.

Source: [`src/asm/source.mach`](../../../src/asm/source.mach)

Uses types from [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.source`](../core/source.md).

| Type | | |
| :--- | :--- | :--- |
| [`Token`](#token) | `rec` | a token of source text |
| [`Kind`](#kind) | `def` | what a statement is |
| [`Statement`](#statement) | `rec` | one statement |
| [`Feed`](#feed) | `rec` | a source of statements |
| [`Lexer`](#lexer) | `rec` | the feed of one text |

| Functions | |
| :--- | :--- |
| [`bytes`](#bytes) | the bytes of `t` in `s` |
| [`lexer`](#lexer-1) | a lexer over the `len` bytes of `text`, whose first byte is at `origin`, in the dialect `source`, handing on statements read from `read`, `len` bytes of the caller's that it fills with the text and blanks comments in |
| [`feed`](#feed-1) | `l` as a feed, which reads it in place |
| [`skipped`](#skipped) | the length of the comment, string or character constant of `source`'s dialect that starts at `at` in the `len` bytes of `text`, 0 where none starts, as the lexer passes it: a comment to its line's end or its `*/`, a string to its closing quote or the line's end and a character constant as `'c` or `'c'` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNCLOSED_STRING` | `str` | `"the string is not closed"` |  |
| `UNCLOSED_COMMENT` | `str` | `"the comment is not closed"` |  |
| `MALFORMED` | `str` | `"the statement is malformed"` |  |
| `LABEL` | `Kind` | `0` |  |
| `DIRECTIVE` | `Kind` | `1` |  |
| `INSTRUCTION` | `Kind` | `2` |  |
| `ASSIGNMENT` | `Kind` | `3` |  |

## Types

### Token

```mach
pub rec Token {
    at:       usize;
    len:      usize;
    position: masc.core.diagnostic.Position;
}
```

a token of source text

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `usize` | its offset in its statement's text |
| `len` | `usize` | its length |
| `position` | `masc.core.diagnostic.Position` | where it starts |

### Kind

```mach
pub def Kind: u8
```

what a statement is

| Field | Type | |
| :--- | :--- | :--- |
| `LABEL` |  | a label, its head the name before the colon, its quotes with it when it is quoted |
| `DIRECTIVE` |  | a directive, its head the name with its dot |
| `INSTRUCTION` |  | an instruction, its head the mnemonic, or empty where the statement starts with what no head spells, which the set's syntax reads around its instruction, as spir-v's `%r =` |
| `ASSIGNMENT` |  | a name given a value, as `b = a + 4`, its head the name, its quotes with it when it is quoted |

### Statement

```mach
pub rec Statement {
    kind: Kind;
    text: *u8;
    head: Token;
    body: Token;
    site: masc.core.diagnostic.Position;
}
```

one statement

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `text` | `*u8` | the text its tokens are in |
| `head` | `Token` | the label's name, the directive's name or the mnemonic, with the form markers in braces that lead it |
| `body` | `Token` | the operands after the head, or the value after an assignment's `=`, white space around them left out, empty for a label |
| `site` | `masc.core.diagnostic.Position` | where the file being assembled states it, its head for source text and the invocation for an expansion |

### Feed

```mach
pub rec Feed {
    context: ptr;
    next:    fun(ptr, *Statement) res[bool, masc.core.diagnostic.Diagnostic];
}
```

a source of statements

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `ptr` | the feed's state |
| `next` | `fun(ptr, *Statement) res[bool, masc.core.diagnostic.Diagnostic]` | the next statement into its second argument, false at the end, or the refusal of malformed text |

### Lexer

```mach
pub rec Lexer {
    text:      *u8;
    read:      *u8;
    len:       usize;
    at:        usize;
    position:  masc.core.diagnostic.Position;
    comment:   str;
    separator: u8;
}
```

the feed of one text

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `*u8` | the text |
| `read` | `*u8` | the caller's copy of the text that statements are read from, every block comment the lexer has passed blanked but for its line ends, so each byte of a statement keeps its line and column |
| `len` | `usize` | its length |
| `at` | `usize` | the offset read to |
| `position` | `masc.core.diagnostic.Position` | the position of `at` |
| `comment` | `str` | the set's comment marker |
| `separator` | `u8` | the set's statement separator |

## Functions

### bytes

```mach
pub fun bytes(s: *Statement, t: Token) View
```

the bytes of `t` in `s`

### lexer

```mach
pub fun lexer(text: *u8, read: *u8, len: usize, origin: masc.core.diagnostic.Position, source: *masc.core.source.Source) Lexer
```

a lexer over the `len` bytes of `text`, whose first byte is at `origin`, in the dialect `source`, handing on
statements read from `read`, `len` bytes of the caller's that it fills with the text and blanks comments in

| Parameter | |
| :--- | :--- |
| `text` | the text |
| `read` | the copy to fill |
| `len` | the length of each |
| `origin` | the position of the first byte |
| `source` | the dialect's comment marker and separator |
| **returns** | the lexer at the start |

### feed

```mach
pub fun feed(l: *Lexer) Feed
```

`l` as a feed, which reads it in place

### skipped

```mach
pub fun skipped(source: *masc.core.source.Source, text: *u8, at: usize, len: usize) usize
```

the length of the comment, string or character constant of `source`'s dialect that starts at `at` in the `len` bytes
of `text`, 0 where none starts, as the lexer passes it: a comment to its line's end or its `*/`, a string to its
closing quote or the line's end and a character constant as `'c` or `'c'`. a block comment never closed runs to `len`

