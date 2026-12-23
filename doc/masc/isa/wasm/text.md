[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **text**

# masc.isa.wasm.text

the tokens of wasm's text format

a module's text is parentheses, atoms and strings, between white space, line comments from `;;` and block comments
`(;` to `;)`, which nest (WebAssembly Specification release 3.0, tag wg-3.0, 6.0-text.lexical). an atom is a run of
the characters the format allows in a keyword, an identifier or a number: a keyword starts with a lower case
letter, an identifier with `$` and a number with a digit or a sign. an identifier may instead be `$` and a string,
which names the bytes the string spells. a string is `"` to `"`, `\` escaping one character or two hex digits.
comments are white space, so a reader of another grammar over the text, as the instruction syntax's, reads a copy
with them blanked.

Source: [`src/isa/wasm/text.mach`](../../../../src/isa/wasm/text.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `def` | what a token is |
| [`Token`](#token) | `rec` | a token: its kind and its bytes, a string's quotes included, and for a broken one why |
| [`Lexer`](#lexer) | `rec` | a cursor over the bytes `text[at..end]` |
| [`Escape`](#escape) | `tag` | what decoding a string's escapes came to |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a lexer over `text[at..end]`, at `at` |
| [`idchar`](#idchar) | whether `c` may stand in an atom, the format's idchar |
| [`blanked`](#blanked) | a copy of the `len` bytes of `text` with each comment and annotation blanked, its bytes spaces and its line breaks kept, a nul after them, so a reader of the copy finds white space where the text has either, which mean nothing to a module, and every position where the text has it |
| [`skipped`](#skipped) | the length of the comments or the string that start at `at` in the `len` bytes of `text`, 0 where neither starts, as the lexer passes them: comments with the white space between them, a line comment to its line's end and a block comment to its close, and a string to its closing quote |
| [`identifier_len`](#identifier_len) | the length of the identifier whose `$` is at `at`: its idchars, or a string after it, as `$"a b"`, which names what the string's bytes spell (6.0-text.lexical.spectec, Tid) |
| [`unescape`](#unescape) | the bytes the string body `text[at..end)`, between its quotes, spells onto `out`, its escapes decoded: `\n`, `\t`, `\r`, `\"`, `\'`, `\\`, two hex digits and `\u{...}` a code point's utf-8 (6.0-text.lexical.spectec, Tstring) |
| [`next`](#next) | the next token, the lexer past it |
| [`ahead`](#ahead) | the token after the one the lexer is at, the lexer left where it was |
| [`is`](#is) | whether atom `t` is the keyword `word` |
| [`identifier`](#identifier) | whether atom `t` is an identifier |
| [`opens`](#opens) | whether `(` and the keyword `word` come next, passed when they do |
| [`skip`](#skip) | the lexer past the rest of the parenthesized form it is inside, its `)` included, false when the text ends first |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNCLOSED_COMMENT` | `str` | `"block comment not closed"` |  |
| `UNCLOSED_STRING` | `str` | `"string not closed"` |  |
| `STRAY` | `str` | `"character the text format allows in no token"` |  |
| `END` | `Kind` | `0` |  |
| `OPEN` | `Kind` | `1` |  |
| `CLOSE` | `Kind` | `2` |  |
| `ATOM` | `Kind` | `3` |  |
| `STRING` | `Kind` | `4` |  |
| `BROKEN` | `Kind` | `5` |  |

## Types

### Kind

```mach
pub def Kind: u8
```

what a token is

### Token

```mach
pub rec Token {
    kind: Kind;
    at:   usize;
    len:  usize;
    why:  str;
}
```

a token: its kind and its bytes, a string's quotes included, and for a broken one why

### Lexer

```mach
pub rec Lexer {
    text: *u8;
    at:   usize;
    end:  usize;
}
```

a cursor over the bytes `text[at..end]`

### Escape

```mach
pub tag Escape: u8 {
    ok;
    bad: usize;
    memory;
}
```

what decoding a string's escapes came to

| Case | Payload | |
| :--- | :--- | :--- |
| `ok` |  | its bytes decoded |
| `bad` | `usize` | the offset of an escape the format does not define |
| `memory` |  | the storage was refused |

## Functions

### make

```mach
pub fun make(text: *u8, at: usize, end: usize) Lexer
```

a lexer over `text[at..end]`, at `at`

| Parameter | |
| :--- | :--- |
| `text` | the text, which the lexer borrows |
| `at` | the offset the lexer starts at |
| `end` | the offset it stops at |
| **returns** | the lexer |

### idchar

```mach
pub fun idchar(c: u8) bool
```

whether `c` may stand in an atom, the format's idchar

### blanked

```mach
pub fun blanked(a: *std.allocator.Allocator, text: *u8, len: usize) res[*u8, std.allocator.Error]
```

a copy of the `len` bytes of `text` with each comment and annotation blanked, its bytes spaces and its line breaks
kept, a nul after them, so a reader of the copy finds white space where the text has either, which mean nothing to a
module, and every position where the text has it. a comment or an annotation never closed is left for the lexer to
refuse

### skipped

```mach
pub fun skipped(text: *u8, at: usize, len: usize) usize
```

the length of the comments or the string that start at `at` in the `len` bytes of `text`, 0 where neither starts, as
the lexer passes them: comments with the white space between them, a line comment to its line's end and a block
comment to its close, and a string to its closing quote. one never closed runs to `len`

### identifier_len

```mach
pub fun identifier_len(text: *u8, at: usize, end: usize) usize
```

the length of the identifier whose `$` is at `at`: its idchars, or a string after it, as `$"a b"`, which names what
the string's bytes spell (6.0-text.lexical.spectec, Tid). 0 for a string not closed before `end`

### unescape

```mach
pub fun unescape(text: *u8, at: usize, end: usize, out: *std.collections.vector.Vector[u8]) Escape
```

the bytes the string body `text[at..end)`, between its quotes, spells onto `out`, its escapes decoded: `\n`, `\t`,
`\r`, `\"`, `\'`, `\\`, two hex digits and `\u{...}` a code point's utf-8 (6.0-text.lexical.spectec, Tstring)

### next

```mach
pub fun next(l: *Lexer) Token
```

the next token, the lexer past it

### ahead

```mach
pub fun ahead(l: *Lexer) Token
```

the token after the one the lexer is at, the lexer left where it was

### is

```mach
pub fun is(l: *Lexer, t: Token, word: str) bool
```

whether atom `t` is the keyword `word`

### identifier

```mach
pub fun identifier(l: *Lexer, t: Token) bool
```

whether atom `t` is an identifier

### opens

```mach
pub fun opens(l: *Lexer, word: str) bool
```

whether `(` and the keyword `word` come next, passed when they do

### skip

```mach
pub fun skip(l: *Lexer) bool
```

the lexer past the rest of the parenthesized form it is inside, its `)` included, false when the text ends first

