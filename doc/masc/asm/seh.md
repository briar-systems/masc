[masc](../README.md) / [asm](README.md) / **seh**

# masc.asm.seh

the windows unwind directives, a layer of rows over the frame facts of `masc.emit.seh`

`.seh_proc` begins a frame as `.cfi_startproc` does, naming the label placed
where it starts, and `.seh_endproc` ends it. each code directive is a row of
`masc.emit.seh.DIRECTIVES` for the object's architecture, read by its
operands into the code it spells and stated as the call frame rules that
code states, so mink lowers the frame to the same unwind data. a register is
a register of the set, read by its syntax's names. `.seh_handler` names the
personality routine, which mink's unwind data always states as both the
exception and the termination handler, so both `@except` and `@unwind` are
required. `.seh_startepilogue` and `.seh_endepilogue` begin and end an
epilogue on the builder (`build.cfi_epilogue_begin` and
`cfi_epilogue_end`), the end standing before the return as llvm-mc writes
it, and each code between them states what its instruction undoes
(`masc.emit.seh`). language data (`.seh_handlerdata`) and chained regions
are no rows.

Source: [`src/asm/seh.mach`](../../../src/asm/seh.mach)

Uses types from [`masc.asm.model`](model.md), [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.emit.seh`](../emit/seh.md).

| Type | | |
| :--- | :--- | :--- |
| [`Text`](#text) | `rec` | what the layer keeps |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the state of a layer over an object, no procedure open |
| [`layer`](#layer) | the layer of the windows unwind rows over the state `t`, which the caller keeps as long as the assembler |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NEVER_ENDED` | `str` | `"the procedure is never ended"` |  |
| `NOT_A_REGISTER` | `str` | `"a register is expected here"` |  |
| `NOT_HERE` | `str` | `"the procedure's name is not the label placed where it starts"` |  |
| `NO_PROC` | `str` | `"the unwind code is outside a procedure"` |  |
| `OTHER` | `str` | `"the unwind code is one of another architecture's windows unwind codes"` |  |
| `UNFIT` | `str` | `"no unwind code of the directive states these operands"` |  |
| `HANDLER` | `str` | `` "the handler is not both `@except` and `@unwind`, as mink's unwind data always states it" `` |  |

## Types

### Text

```mach
pub rec Text {
    site: opt[masc.core.diagnostic.Position];
    proc: masc.emit.seh.Proc;
}
```

what the layer keeps

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `opt[masc.core.diagnostic.Position]` | where the open procedure was started, none when none is open |
| `proc` | `masc.emit.seh.Proc` | the open procedure's codes |

## Functions

### make

```mach
pub fun make() Text
```

the state of a layer over an object, no procedure open

### layer

```mach
pub fun layer(t: *Text) masc.asm.model.Layer
```

the layer of the windows unwind rows over the state `t`, which the caller keeps as long as the assembler

