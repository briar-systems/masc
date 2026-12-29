[masc](../README.md) / [build](README.md) / **frame**

# masc.build.frame

frames and constant-time ranges: the rules a function's frame follows and the ranges mink keeps, stated at statements

a frame and a constant-time range are handed to mink as typed records:
`cfi_start`, `cfi` and `cfi_end` state a function's frame by rules at the
statements they precede, starting from the frame the set states for the
architecture, and `ct_begin` and `ct_end` mark a range mink's object keeps
in memory. masc writes no frame bytes, mink owns them.

`cfi_epilogue_begin` and `cfi_epilogue_end` mark an epilogue within the
open frame, and the rules between them state what each of its
instructions undoes. the end is marked before the return, as
`.seh_endepilogue` stands, so the span mink's `frame.Rule.epilogue` holds
ends past the statement after it. the builder restates the state the body
holds past the return, remembered where the epilogue begins and restored
there, so no producer restates it.

Source: [`src/build/frame.mach`](../../../src/build/frame.mach)

| Functions | |
| :--- | :--- |
| [`statement_at`](#statement_at) | the section and statement the cursor of the current section is at, refused before one is switched to or in a section the format holds its traits in |
| [`ct_begin`](#ct_begin) | the statements from the cursor of the current section marked as built to run in constant time, up to the cursor `ct_end` is called at, which each format writes as the mink note |
| [`ct_end`](#ct_end) | the constant-time range begun last ended at the cursor of the current section, the section it begun in |
| [`all_closed`](#all_closed) | refused while a constant-time range or a frame is left open, which a finish asks before it changes anything, as the frames are reordered in one and the open frame is the one begun last |
| [`cfi_start`](#cfi_start) | the frame of the function `function` begun at the cursor of the current section, its rules starting from the frame the set states its architecture's functions start in, as `.cfi_startproc` begins one |
| [`cfa`](#cfa) | the canonical frame address the open frame's rules leave at the cursor, none when no frame is open |
| [`cfi`](#cfi) | rule `rule` of the open frame taking effect at the cursor of the current section, as a `.cfi_*` directive states one |
| [`cfi_personality`](#cfi_personality) | the open frame's personality routine, at `p` |
| [`cfi_lsda`](#cfi_lsda) | the open frame's language specific data, at `p` |
| [`cfi_sections`](#cfi_sections) | the tables every frame is written to, as `.cfi_sections` states them, in place of the format's default |
| [`cfi_signal`](#cfi_signal) | the open frame made a signal handler's, as `.cfi_signal_frame` makes one |
| [`cfi_epilogue_begin`](#cfi_epilogue_begin) | an epilogue of the open frame begun at the cursor of the current section, where the state its body holds is remembered |
| [`cfi_epilogue_end`](#cfi_epilogue_end) | the open epilogue ended before its return, the statement at the cursor of the current section, as `.seh_endepilogue` stands: its span runs from where it begun to past the return, and the state its body holds is restored there |
| [`cfi_end`](#cfi_end) | the open frame ended at the cursor of the current section, the section it begun in, past every statement its rules take effect at, so past an epilogue's return |
| [`order_frames`](#order_frames) | the frames in the order of their sections and starts, whatever order they were begun in, as each section's relocations and line records are: a section's text holds its frames in that order, and nothing in the object keeps the order its producer moved between sections in |
| [`ct_count`](#ct_count) | how many constant-time ranges the source stated |
| [`ct_at`](#ct_at) | constant-time range `i`, which `ct_count` bounds |
| [`frame_count`](#frame_count) | how many frames the source stated, in the order of their sections and starts once finished |
| [`frame_at`](#frame_at) | frame `i`, which `frame_count` bounds |
| [`rule_at`](#rule_at) | rule `i` among every frame's, which a frame's `rules` and `count` bound |
| [`frame_to`](#frame_to) | the tables every frame is written to as the source stated them, none for the format's default |

---

## Functions

### statement_at

```mach
pub fun statement_at(b: *Builder) res[Ct, Refusal]
```

the section and statement the cursor of the current section is at, refused before one is switched to or in a section
the format holds its traits in

### ct_begin

```mach
pub fun ct_begin(b: *Builder) err[Refusal]
```

the statements from the cursor of the current section marked as built to run in constant time, up to the cursor
`ct_end` is called at, which each format writes as the mink note

### ct_end

```mach
pub fun ct_end(b: *Builder) err[Refusal]
```

the constant-time range begun last ended at the cursor of the current section, the section it begun in

### all_closed

```mach
pub fun all_closed(b: *Builder) err[Refusal]
```

refused while a constant-time range or a frame is left open, which a finish asks before it changes anything, as the
frames are reordered in one and the open frame is the one begun last

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| **returns** | the refusal of an open range or frame |

### cfi_start

```mach
pub fun cfi_start(b: *Builder, function: Label) err[Refusal]
```

the frame of the function `function` begun at the cursor of the current section, its rules starting from the frame
the set states its architecture's functions start in, as `.cfi_startproc` begins one. the builder hands mink typed
frame records, and mink writes their bytes

### cfa

```mach
pub fun cfa(b: *Builder) opt[Cfa]
```

the canonical frame address the open frame's rules leave at the cursor, none when no frame is open

### cfi

```mach
pub fun cfi(b: *Builder, rule: mink.model.frame.Rule) err[Refusal]
```

rule `rule` of the open frame taking effect at the cursor of the current section, as a `.cfi_*` directive states one.
an expression's bytes are copied, so they need only outlive the call. an epilogue's mark is `cfi_epilogue_begin` and
`cfi_epilogue_end`'s, never a rule stated here, and a rule that flips whether the return address is signed needs an
architecture whose table states one

### cfi_personality

```mach
pub fun cfi_personality(b: *Builder, p: Pointed) err[Refusal]
```

the open frame's personality routine, at `p`

### cfi_lsda

```mach
pub fun cfi_lsda(b: *Builder, p: Pointed) err[Refusal]
```

the open frame's language specific data, at `p`

### cfi_sections

```mach
pub fun cfi_sections(b: *Builder, to: mink.model.frame.Destinations)
```

the tables every frame is written to, as `.cfi_sections` states them, in place of the format's default

### cfi_signal

```mach
pub fun cfi_signal(b: *Builder) err[Refusal]
```

the open frame made a signal handler's, as `.cfi_signal_frame` makes one

### cfi_epilogue_begin

```mach
pub fun cfi_epilogue_begin(b: *Builder) err[Refusal]
```

an epilogue of the open frame begun at the cursor of the current section, where the state its body holds is
remembered. the rules up to `cfi_epilogue_end` state what each instruction of the epilogue undoes, each at the
statement after its instruction

### cfi_epilogue_end

```mach
pub fun cfi_epilogue_end(b: *Builder) err[Refusal]
```

the open epilogue ended before its return, the statement at the cursor of the current section, as `.seh_endepilogue`
stands: its span runs from where it begun to past the return, and the state its body holds is restored there

### cfi_end

```mach
pub fun cfi_end(b: *Builder) err[Refusal]
```

the open frame ended at the cursor of the current section, the section it begun in, past every statement its rules
take effect at, so past an epilogue's return

### order_frames

```mach
pub fun order_frames(b: *Builder) err[Refusal]
```

the frames in the order of their sections and starts, whatever order they were begun in, as each section's
relocations and line records are: a section's text holds its frames in that order, and nothing in the object keeps
the order its producer moved between sections in. a frame's rules stay where they are, its own range names them

### ct_count

```mach
pub fun ct_count(b: *Builder) usize
```

how many constant-time ranges the source stated

### ct_at

```mach
pub fun ct_at(b: *Builder, i: usize) Ct
```

constant-time range `i`, which `ct_count` bounds

### frame_count

```mach
pub fun frame_count(b: *Builder) usize
```

how many frames the source stated, in the order of their sections and starts once finished

### frame_at

```mach
pub fun frame_at(b: *Builder, i: usize) Frame
```

frame `i`, which `frame_count` bounds

### rule_at

```mach
pub fun rule_at(b: *Builder, i: usize) Rule
```

rule `i` among every frame's, which a frame's `rules` and `count` bound

### frame_to

```mach
pub fun frame_to(b: *Builder) opt[mink.model.frame.Destinations]
```

the tables every frame is written to as the source stated them, none for the format's default

