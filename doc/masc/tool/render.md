[masc](../README.md) / [tool](README.md) / **render**

# masc.tool.render

diagnostics and exit codes in the form of mach's command line

a diagnostic is a headline naming its code and its wording, and, when it is
about text, the place and the line it points into:

    error[asm.refused] unknown instruction
      @ a.s:3:5
    3 |     frob a0
      |     ^^^^

a refusal of masc's own text is spelled by `unmet.spell_refusal`,
and a failure of mink's by `mink.diag.render`, so each wording has one
owner and this module only places it.

Source: [`src/tool/render.mach`](../../../src/tool/render.mach)

Uses types from [`masc.build.refusal`](../build/refusal.md), [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.unmet`](../core/unmet.md), [`masc.tool.text`](text.md).

| Type | | |
| :--- | :--- | :--- |
| [`Exit`](#exit) | `def` | how a command ends, the same codes in mach, mirl, masc and mink, kept so by hand |

| Functions | |
| :--- | :--- |
| [`exit_of`](#exit_of) | the exit a failure of mink ends a command with |
| [`begin`](#begin) | `error[code] `, which the caller's wording follows |
| [`headline`](#headline) | `error[code] message` and a newline |
| [`warned`](#warned) | `warning[code] message` and a newline |
| [`quoted`](#quoted) | `error[code] message 'subject'` and a newline, as mach names the word it refused |
| [`place`](#place) | the place of `span` in `src[0..len]`, named `name`, the `@` in the gutter's bar column, and the line it starts on, its bytes marked |
| [`refusal`](#refusal) | the refusal worded `message` of `span` in `src[0..len]`, named `name`, that needed `u`, which words what it needed |
| [`mode`](#mode) | the refusal of a context that does not enter its architecture, naming the architecture and what its entry needs |
| [`failure`](#failure) | the failure `f` of mink under the code `code`, in mink's own wording and form |
| [`refused`](#refused) | the failure `f` refusing the value given for one part, under the code `code`: `error[code] text 'given'`, as mach names the word it refused |
| [`said`](#said) | the message of the failure `f` in mink's wording, its item set in |
| [`unprinted`](#unprinted) | the refusal `f` to disassemble the object `o` of the file `name`, and the section or the place in the module its format builds it was found at |
| [`unwritten_abi`](#unwritten_abi) | the conventions of the object the file `name` holds, the abi row `abi`, which its text does not state, as the note that --abi gives the assembler them again |
| [`unwritten_trait`](#unwritten_trait) | the trait row `row` of the object the file `name` holds, which its text does not state, as the note naming its axis and value and who gives it the assembler again |
| [`unwritten_facts`](#unwritten_facts) | the `count` facts of one kind the object the file `name` holds, which its text does not state, as the note naming them |
| [`unwritten_directive`](#unwritten_directive) | the link directive `w` of the object `o` the file `name` holds, which its text does not state, as the note naming its kind and its text, or its symbol where it has no text |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SUCCESS` | `Exit` | `0` |  |
| `USER` | `Exit` | `1` |  |
| `INTERNAL` | `Exit` | `2` |  |
| `ENVIRONMENT` | `Exit` | `3` |  |

## Types

### Exit

```mach
pub def Exit: i64
```

how a command ends, the same codes in mach, mirl, masc and mink, kept so by hand

| Field | Type | |
| :--- | :--- | :--- |
| `SUCCESS` |  | it did what was asked |
| `USER` |  | what it was asked was refused, or is valid and not done yet |
| `INTERNAL` |  | masc or a library it builds on broke an invariant |
| `ENVIRONMENT` |  | the system refused storage, a file or a stream |

## Functions

### exit_of

```mach
pub fun exit_of(f: mink.base.fail.Fail) Exit
```

the exit a failure of mink ends a command with

### begin

```mach
pub fun begin(t: *masc.tool.text.Text, code: str)
```

`error[code] `, which the caller's wording follows

### headline

```mach
pub fun headline(t: *masc.tool.text.Text, code: str, message: str)
```

`error[code] message` and a newline

### warned

```mach
pub fun warned(t: *masc.tool.text.Text, code: str, message: str)
```

`warning[code] message` and a newline

### quoted

```mach
pub fun quoted(t: *masc.tool.text.Text, code: str, message: str, subject: str)
```

`error[code] message 'subject'` and a newline, as mach names the word it refused

### place

```mach
pub fun place(t: *masc.tool.text.Text, name: str, src: *u8, len: usize, span: masc.core.diagnostic.Span)
```

the place of `span` in `src[0..len]`, named `name`, the `@` in the gutter's bar column, and the line it starts on,
its bytes marked

### refusal

```mach
pub fun refusal(t: *masc.tool.text.Text, code: str, name: str, src: *u8, len: usize, message: str, about: View, cut: bool, span: masc.core.diagnostic.Span, u: *masc.core.unmet.Unmet)
```

the refusal worded `message` of `span` in `src[0..len]`, named `name`, that needed `u`, which words what it needed. the
label it is about, `about`, follows the wording in quotes, `cut` when the refusal keeps only its start, and nothing
does for one of no bytes

### mode

```mach
pub fun mode(t: *masc.tool.text.Text, code: str, m: *masc.build.refusal.Mismatch)
```

the refusal of a context that does not enter its architecture, naming the architecture and what its entry needs

### failure

```mach
pub fun failure(t: *masc.tool.text.Text, code: str, f: mink.base.fail.Fail)
```

the failure `f` of mink under the code `code`, in mink's own wording and form

### refused

```mach
pub fun refused(t: *masc.tool.text.Text, code: str, f: mink.base.fail.Fail)
```

the failure `f` refusing the value given for one part, under the code `code`: `error[code] text 'given'`, as mach
names the word it refused

### said

```mach
pub fun said(t: *masc.tool.text.Text, f: mink.base.fail.Fail)
```

the message of the failure `f` in mink's wording, its item set in

### unprinted

```mach
pub fun unprinted(t: *masc.tool.text.Text, code: str, name: str, o: *mink.model.object.Object, f: mink.base.fail.Fail)
```

the refusal `f` to disassemble the object `o` of the file `name`, and the section or the place in the module its format
builds it was found at

### unwritten_abi

```mach
pub fun unwritten_abi(t: *masc.tool.text.Text, name: str, abi: *mink.catalog.arch.Abi)
```

the conventions of the object the file `name` holds, the abi row `abi`, which its text does not state, as the note
that --abi gives the assembler them again

### unwritten_trait

```mach
pub fun unwritten_trait(t: *masc.tool.text.Text, name: str, row: *mink.catalog.trait.Trait)
```

the trait row `row` of the object the file `name` holds, which its text does not state, as the note naming its axis
and value and who gives it the assembler again

### unwritten_facts

```mach
pub fun unwritten_facts(t: *masc.tool.text.Text, name: str, count: u64, noun: str)
```

the `count` facts of one kind the object the file `name` holds, which its text does not state, as the note naming them

| Parameter | |
| :--- | :--- |
| `noun` | what that many of the kind are called |

### unwritten_directive

```mach
pub fun unwritten_directive(t: *masc.tool.text.Text, name: str, o: *mink.model.object.Object, w: *mink.model.object.Directive)
```

the link directive `w` of the object `o` the file `name` holds, which its text does not state, as the note naming its
kind and its text, or its symbol where it has no text

