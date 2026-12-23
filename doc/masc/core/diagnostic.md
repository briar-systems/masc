[masc](../README.md) / [core](README.md) / **diagnostic**

# masc.core.diagnostic

the one diagnostic of text masc reads

every refusal of source text, an assembly line, an inline block or a
selection spelling, is a message at a span with its line and column. a
reader knows the position its text starts at, so a span inside an inline
block is already a span of the caller's file. refusals of binary streams
and of registered tables have no text and are not diagnostics.

Source: [`src/core/diagnostic.mach`](../../../src/core/diagnostic.mach)

Uses types from [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Position`](#position) | `rec` | a place in source text |
| [`Span`](#span) | `rec` | bytes of source text from `start` |
| [`Diagnostic`](#diagnostic) | `rec` | why text was refused, and where |

| Functions | |
| :--- | :--- |
| [`advance`](#advance) | the position just past `text[0..len]`, where `from` is the position of `text[0]` |
| [`refusal`](#refusal) | a diagnostic of `message` at `text[at..at + len]`, where `origin` is the position of `text[0]` |
| [`unmet`](#unmet) | a diagnostic of `message` at `text[at..at + len]` that the selection would not have refused had it held `required` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `START` | `Position` | `Position{...}` | the start of a file |

## Types

### Position

```mach
pub rec Position {
    offset: usize;
    line:   u32;
    column: u32;
}
```

a place in source text

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `usize` | the byte offset from the start of the file |
| `line` | `u32` | the line, from 1 |
| `column` | `u32` | the byte column within the line, from 1 |

### Span

```mach
pub rec Span {
    start: Position;
    len:   usize;
}
```

bytes of source text from `start`

### Diagnostic

```mach
pub rec Diagnostic {
    message:  str;
    span:     Span;
    requires: masc.core.requirement.Requirement;
    cause:    opt[Fail];
}
```

why text was refused, and where

| Field | Type | |
| :--- | :--- | :--- |
| `message` | `str` | the wording |
| `span` | `Span` | the text refused |
| `requires` | `masc.core.requirement.Requirement` | what the selection must hold to admit what was refused, `requirement.NO_ALTERNATIVES` when the refusal is not about one |
| `cause` | `opt[Fail]` | mink's refusal of what the text stated, in mink's words, none where masc refused it alone |

## Functions

### advance

```mach
pub fun advance(from: Position, text: *u8, len: usize) Position
```

the position just past `text[0..len]`, where `from` is the position of `text[0]`

### refusal

```mach
pub fun refusal(message: str, origin: Position, text: *u8, at: usize, len: usize) Diagnostic
```

a diagnostic of `message` at `text[at..at + len]`, where `origin` is the position of `text[0]`

### unmet

```mach
pub fun unmet(message: str, required: masc.core.requirement.Requirement, origin: Position, text: *u8, at: usize, len: usize) Diagnostic
```

a diagnostic of `message` at `text[at..at + len]` that the selection would not have refused had it held `required`

