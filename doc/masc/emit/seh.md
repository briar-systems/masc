[masc](../README.md) / [emit](README.md) / **seh**

# masc.emit.seh

windows unwind codes as call frame facts on the builder, and the builder's frames as those codes

a coff object's frames are mink's frame records, which mink lowers to the
machine's function table and unwind data: Win64 UNWIND_INFO on x86-64 and
ARM64 .xdata on arm64. an assembler states them by `.seh_` directives, each
one unwind operation. a code here is one such operation, and its meaning is
the call frame rules it states at the cursor, from the canonical frame
address the rules so far leave, as mink's lowering reads them back
(`mink.lower.unwind.win64` and `arm64`): a push moves the stack by eight
bytes and saves a register at its new top, an allocation moves the stack, a
frame register takes the canonical frame address from the stack pointer, a
save from x86-64's frame base or arm64's stack pointer saves a register
there, an arm64 pre-indexed save moves the stack and saves at its new top,
and the end of the prologue is mink's prologue end mark. so `.seh_`
directives read through these codes give mink the same records it lowers
to the same unwind data.

an epilogue is the builder's span (`build.cfi_epilogue_begin` and
`cfi_epilogue_end`), which mink reads as `frame.Rule.epilogue`. inside it
an arm64 code follows the instruction that undoes the prologue operation
it names, and states what that instruction undoes: an allocation moves
the stack back, a save restores its registers and a pre-indexed one moves
the stack back past them, a frame register takes the canonical frame
address back to the stack pointer, and a nop states nothing. mink derives
which codes an epilogue shares with the prologue or another epilogue, so
masc states none of it. x64's epilogues are spans with no codes inside,
as Win64 states none.

the builder's frames are written back as codes the same way: the rules of
each step of a frame's prologue are walked from the state the step began
in, the codes that take that state to the next are found as mink's
lowering classifies the step, and those codes are applied to the step's
first state by their own meaning, so a step whose codes do not state what
its rules state is refused. a rule past the prologue that changes the
state, which no code states, is refused, and so is a step at the
function's start, which Win64 states only as a machine frame. on arm64 every
prologue instruction states one code, a nop where it states none. inside an
epilogue's span a rule may change the state, and the codes of each step are
the operation that takes its state back to the one before, as mink's
lowering classifies an epilogue's instruction, read back both ways: by the
code's own rules to the state before, and by the rules it states inside an
epilogue to the state after. outside the prologue and the epilogues the
state is the body's, which the builder restates past each epilogue's
return. on arm64 every epilogue instruction but its return states one code,
a nop where it states none.

the directives of each code are rows (`DIRECTIVES`), which the assembler's
`.seh_` layer reads and the listing writes, one table for both.

Source: [`src/emit/seh.mach`](../../../src/emit/seh.mach)

Uses types from [`masc.build.refusal`](../build/refusal.md), [`masc.build.state`](../build/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Machine`](#machine) | `tag` | the windows unwind codes of an architecture |
| [`Saved`](#saved) | `rec` | a register saved by an arm64 code, one or a pair |
| [`Placed`](#placed) | `rec` | a register and an offset |
| [`Code`](#code) | `tag` | one windows unwind operation |
| [`Proc`](#proc) | `rec` | what a procedure's codes keep that its rules do not: x86-64's frame base, the canonical frame address's offset from the stack pointer where the frame register is set |
| [`Rules`](#rules) | `rec` | the rules a code states, at most four |
| [`Slot`](#slot) | `rec` | where a register is saved, and how wide |
| [`Walked`](#walked) | `rec` | the rules in effect at one statement: the canonical frame address and, per dwarf register, where it is saved |
| [`Codes`](#codes) | `rec` | the codes of one frame step, at most eight |
| [`Step`](#step) | `rec` | a step of a frame's codes, before statement `at` of its section, written in field order |
| [`Written`](#written) | `rec` | a frame's codes, step by step |
| [`Uncoded`](#uncoded) | `rec` | why a frame's codes were not found, and the statement of its section the step was before |
| [`Operands`](#operands) | `tag` | how a directive's operands spell its code |
| [`Second`](#second) | `tag` | what an arm64 save directive saves with its first register: nothing, the next register or the link register |
| [`Directive`](#directive) | `rec` | a `.seh_` directive and the code it spells |
| [`Spelled`](#spelled) | `rec` | a directive that spells a code, with the register, its width and the bytes it names, as `spelling` finds it |

| Functions | |
| :--- | :--- |
| [`machine_of`](#machine_of) | the machine whose unwind codes state the frames of `a`, none for one that has none |
| [`begin`](#begin) | a procedure begun of `m`'s codes |
| [`rules_of`](#rules_of) | the rules code `c` states of a procedure `p` whose canonical frame address is `reg` plus `off`, and what it leaves in `p`: inside an epilogue what its instruction undoes, and otherwise the prologue operation it names |
| [`state`](#state) | code `c` stated at the cursor of builder `b`, in procedure `p`, as the rules it states |
| [`codes`](#codes-1) | the codes of frame `f` of builder `b`, written into `out`: each step of its prologue the codes that state it, as mink's lowering classifies the step and as their own rules state it again, the prologue's end where it is marked, and on arm64 a nop for each prologue instruction whose step states none |
| [`of_machine`](#of_machine) | whether `d` is a directive of machine `m` |
| [`named`](#named) | the directive of machine `m` named `name`, none when it has none of that name |
| [`width_named`](#width_named) | the width of a save of arm64 register `reg`, its dwarf number, named by a register `bits` wide: Q_WIDTH for a SIMD register named by its q form, frame.NATURAL otherwise |
| [`code_of`](#code_of) | the code directive `d` spells with register `reg`, its dwarf number, NONE for none, saved `width` bytes wide, and `n` bytes, none when they do not fit it: a register of another class or width than it saves, a fixed register named, or a stack move past its limit |
| [`spelling`](#spelling) | the directive of machine `m` that spells code `c`, the first whose code it is, none when none does |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_UNWIND` | `str` | `"frame on an architecture whose windows unwind codes masc states none of"` |  |
| `NOT_SP` | `str` | `"unwind code that moves the stack once the canonical frame address is no longer the stack pointer"` |  |
| `FRAMED` | `str` | `"unwind code that sets the frame register twice"` |  |
| `UNCODED` | `str` | `"frame step whose rules no windows unwind code states"` |  |
| `AT_START` | `str` | `"frame rule at the function's start, which windows states only as a machine frame"` |  |
| `PAST` | `str` | `"frame rule past the prologue that changes the frame, which no windows unwind code states"` |  |
| `PROLOGUE` | `str` | `"frame rule in the prologue other than a move of the stack, a save or a frame register"` |  |
| `BASE_MOVES` | `str` | `"register saved before the prologue moves the base its offset is from"` |  |
| `LSDA` | `str` | `"frame with language specific data, which .seh_handlerdata states as data masc does not read"` |  |
| `INDIRECT` | `str` | `"personality routine through a slot, which no windows handler names"` |  |
| `TWO_ENDS` | `str` | `"prologue ended twice"` |  |
| `LONG` | `str` | `"frame whose prologue states more steps than the listing writes"` |  |
| `PAIRED` | `str` | `"registers saved together that no arm64 unwind code saves together"` |  |
| `INSIDE` | `str` | `"unwind code inside an epilogue that no epilogue code of the machine states"` |  |
| `UNFRAMED` | `str` | `"epilogue code that undoes a frame register the canonical frame address is not from"` |  |
| `EARLY` | `str` | `"epilogue begun before the prologue ends"` |  |
| `EPILOGUES` | `str` | `"frame with more epilogues, or deeper remembered states, than the listing writes"` |  |
| `Q_WIDTH` | `u16` | `16` | the width of a save of a SIMD register's full q form |
| `NONE` | `u16` | `0xFFFF` | no register |
| `REGISTERS` | `usize` | `128` | the registers a state follows |
| `MAX_STEPS` | `u32` | `128` | the most steps a frame is written in |
| `X64` | `u8` | `0` |  |
| `ARM64` | `u8` | `1` |  |
| `PUSH` | `u8` | `0` |  |
| `ALLOC` | `u8` | `1` |  |
| `FRAME` | `u8` | `2` |  |
| `BASED` | `u8` | `3` |  |
| `SAVED` | `u8` | `4` |  |
| `MACHINE` | `u8` | `5` |  |
| `END` | `u8` | `6` |  |
| `NOP` | `u8` | `7` |  |
| `A64_FLOAT` | `u16` | `64` | the dwarf numbers of arm64's floating point registers, d0 at 64 |
| `DIRECTIVE_COUNT` | `usize` | `28` | the directives, an arm64 save's rows in the order mink's lowering prefers its codes (`mink.lower.unwind.arm64`, `code_of`): the dedicated codes, then save_any_reg, so the first row that spells a save is the code mink writes |
| `DIRECTIVES` | `[DIRECTIVE_COUNT]Directive` | `[DIRECTIVE_COUNT]Directive{...}` |  |

## Types

### Machine

```mach
pub tag Machine: u8 {
    x64;
    arm64;
}
```

the windows unwind codes of an architecture

| Case | Payload | |
| :--- | :--- | :--- |
| `x64` |  | Win64 UNWIND_INFO, x86-64's |
| `arm64` |  | ARM64 .xdata, arm64's |

### Saved

```mach
pub rec Saved {
    first:  u16;
    second: u16;
    at:     i64;
    pre:    i64;
    width:  u16;
}
```

a register saved by an arm64 code, one or a pair

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `u16` | the register, its dwarf number |
| `second` | `u16` | the second of a pair, NONE for one alone |
| `at` | `i64` | where the first is saved above the stack pointer, for a save that moves no stack |
| `pre` | `i64` | the bytes the stack moves before it saves at its new top, 0 for none |
| `width` | `u16` | the bytes saved of each register, frame.NATURAL for its x or d form, Q_WIDTH for a SIMD register's q form |

### Placed

```mach
pub rec Placed {
    reg:    u16;
    offset: i64;
}
```

a register and an offset

### Code

```mach
pub tag Code: u8 {
    push:      u16;
    alloc:     i64;
    frame:     Placed;
    based:     Placed;
    saved:     Saved;
    machframe: bool;
    end;
    nop;
}
```

one windows unwind operation

| Case | Payload | |
| :--- | :--- | :--- |
| `push` | `u16` | x86-64's register pushed |
| `alloc` | `i64` | the bytes the stack moves |
| `frame` | `Placed` | the frame register set the offset above the stack pointer, x86-64's register or arm64's frame pointer |
| `based` | `Placed` | x86-64's register saved the offset above its frame base, a general or an xmm register |
| `saved` | `Saved` | arm64's register or pair saved |
| `machframe` | `bool` | x86-64's machine frame, with an error code past it when true |
| `end` |  | the end of the prologue |
| `nop` |  | an arm64 prologue instruction that states nothing |

### Proc

```mach
pub rec Proc {
    machine:  Machine;
    base:     opt[i64];
    loose:    bool;
    ended:    bool;
    epilogue: bool;
}
```

what a procedure's codes keep that its rules do not: x86-64's frame base, the canonical frame address's offset
from the stack pointer where the frame register is set

| Field | Type | |
| :--- | :--- | :--- |
| `machine` | `Machine` | whose codes |
| `base` | `opt[i64]` | the frame base, none before the frame register is set |
| `loose` | `bool` | whether a register is saved from the stack pointer before the frame register is set, which the base the prologue's end leaves must then be |
| `ended` | `bool` | whether the prologue has ended |
| `epilogue` | `bool` | whether an epilogue is open, its codes stating what their instructions undo |

### Rules

```mach
pub rec Rules {
    at:  [4]mink.model.frame.Rule;
    len: u32;
}
```

the rules a code states, at most four

### Slot

```mach
pub rec Slot {
    saved: bool;
    at:    i64;
    width: u16;
}
```

where a register is saved, and how wide

### Walked

```mach
pub rec Walked {
    reg:   u16;
    off:   i64;
    slots: [REGISTERS]Slot;
}
```

the rules in effect at one statement: the canonical frame address and, per dwarf register, where it is saved

### Codes

```mach
pub rec Codes {
    at:   [8]Code;
    len:  u32;
    full: bool;
}
```

the codes of one frame step, at most eight

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[8]Code` | the codes |
| `len` | `u32` | how many |
| `full` | `bool` | whether the step needs more |

### Step

```mach
pub rec Step {
    at:    u32;
    codes: Codes;
    end:   bool;
    open:  bool;
    close: bool;
}
```

a step of a frame's codes, before statement `at` of its section, written in field order

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the statement |
| `codes` | `Codes` | its codes, in the order written |
| `end` | `bool` | whether the prologue ends there, after its codes |
| `open` | `bool` | whether an epilogue begins there |
| `close` | `bool` | whether an epilogue's return is the statement, the epilogue's end before it |

### Written

```mach
pub rec Written {
    machine: Machine;
    steps:   [128]Step;
    count:   u32;
    end:     u32;
}
```

a frame's codes, step by step

| Field | Type | |
| :--- | :--- | :--- |
| `machine` | `Machine` | whose codes |
| `steps` | `[128]Step` | each step that states a code, ends the prologue, or begins or ends an epilogue, in statement order |
| `count` | `u32` | how many |
| `end` | `u32` | the statement the prologue ends before |

### Uncoded

```mach
pub rec Uncoded {
    message: str;
    at:      u32;
}
```

why a frame's codes were not found, and the statement of its section the step was before

### Operands

```mach
pub tag Operands: u8 {
    none;
    register;
    bytes;
    both;
    code;
}
```

how a directive's operands spell its code

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no operand |
| `register` |  | a register |
| `bytes` |  | a number of bytes |
| `both` |  | a register, then a number of bytes |
| `code` |  | an optional `@code` |

### Second

```mach
pub tag Second: u8 {
    alone;
    next;
    link;
}
```

what an arm64 save directive saves with its first register: nothing, the next register or the link register

| Case | Payload | |
| :--- | :--- | :--- |
| `alone` |  | one register |
| `next` |  | the register after the first |
| `link` |  | the link register |

### Directive

```mach
pub rec Directive {
    name:     str;
    machine:  u8;
    operands: Operands;
    kind:     u8;
    fixed:    u16;
    second:   Second;
    pre:      bool;
    float:    bool;
    limit:    i64;
    any:      bool;
}
```

a `.seh_` directive and the code it spells

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the directive |
| `machine` | `u8` | whose code |
| `operands` | `Operands` | how its operands spell the code |
| `kind` | `u8` | which code: 0 push, 1 alloc, 2 frame, 3 based, 4 saved, 5 machframe, 6 end, 7 nop |
| `fixed` | `u16` | for an arm64 save, the first register it saves when the directive names none, NONE for one it names, or for a frame, the frame register when it names none |
| `second` | `Second` | for an arm64 save, what it saves with the first |
| `pre` | `bool` | for an arm64 save, whether it moves the stack first |
| `float` | `bool` | for an arm64 save, whether its registers are floating point |
| `limit` | `i64` | for an arm64 save that moves the stack and fixes its first register, the most bytes it moves, 0 for none |
| `any` | `bool` | for an arm64 save, whether it saves any general or SIMD register, a SIMD one in its d or q form, as save_any_reg does, float then unread |

### Spelled

```mach
pub rec Spelled {
    directive: *Directive;
    reg:       u16;
    width:     u16;
    bytes:     i64;
}
```

a directive that spells a code, with the register, its width and the bytes it names, as `spelling` finds it

## Functions

### machine_of

```mach
pub fun machine_of(a: *mink.catalog.arch.Arch) opt[Machine]
```

the machine whose unwind codes state the frames of `a`, none for one that has none

### begin

```mach
pub fun begin(m: Machine) Proc
```

a procedure begun of `m`'s codes

### rules_of

```mach
pub fun rules_of(c: Code, reg: u16, off: i64, p: *Proc) res[Rules, str]
```

the rules code `c` states of a procedure `p` whose canonical frame address is `reg` plus `off`, and what it leaves
in `p`: inside an epilogue what its instruction undoes, and otherwise the prologue operation it names

### state

```mach
pub fun state(b: *masc.build.state.Builder, p: *Proc, c: Code) err[masc.build.refusal.Refusal]
```

code `c` stated at the cursor of builder `b`, in procedure `p`, as the rules it states

### codes

```mach
pub fun codes(b: *masc.build.state.Builder, f: masc.build.state.Frame, out: *Written) res[*Written, Uncoded]
```

the codes of frame `f` of builder `b`, written into `out`: each step of its prologue the codes that state it, as
mink's lowering classifies the step and as their own rules state it again, the prologue's end where it is marked,
and on arm64 a nop for each prologue instruction whose step states none. the frame base x86-64's saves are from is
the canonical frame address's offset where the frame register is set, or where the prologue ends with none, and a
save before that base moves is refused, as its code would read back from another base. each epilogue's span begins
and ends where the builder marked it, and each step inside it is the codes `epilogue_codes` finds

### of_machine

```mach
pub fun of_machine(d: *Directive, m: Machine) bool
```

whether `d` is a directive of machine `m`

### named

```mach
pub fun named(m: Machine, name: str) opt[*Directive]
```

the directive of machine `m` named `name`, none when it has none of that name

### width_named

```mach
pub fun width_named(m: Machine, reg: u16, bits: u64) u16
```

the width of a save of arm64 register `reg`, its dwarf number, named by a register `bits` wide: Q_WIDTH for a SIMD
register named by its q form, frame.NATURAL otherwise

### code_of

```mach
pub fun code_of(d: *Directive, reg: u16, width: u16, n: i64, at_code: bool) opt[Code]
```

the code directive `d` spells with register `reg`, its dwarf number, NONE for none, saved `width` bytes wide, and `n`
bytes, none when they do not fit it: a register of another class or width than it saves, a fixed register named, or
a stack move past its limit

### spelling

```mach
pub fun spelling(m: Machine, c: Code) opt[Spelled]
```

the directive of machine `m` that spells code `c`, the first whose code it is, none when none does

