[masc](../README.md) / [asm](README.md) / **cfi**

# masc.asm.cfi

the call frame directives, a layer of rows over the calls of `masc.emit.cfi`

each row reads its operands and makes the call of the same name on the
assembler's builder, so the text is only a front end: what a directive
states is what the call states. a register is a register of the set, read by
its syntax's names. an offset is a constant number of bytes. a directive outside a
procedure, an end without a start, a restore where no state is remembered
and a procedure left open at the end of the source are refused.

a personality or lsda pointer's encoding is read through mink's table of
DW_EH_PE bytes (`mink.lower.unwind.pointer`), its one owner. its format and
base are mink's to choose, as every frame byte is, so only whether it states
none (0xff) and whether it is indirect is kept: an indirect pointer names a
slot of the object holding the address. `.cfi_sections` names the tables the frames
are written to through mink's destinations (`mink.model.frame.named`), and
`.cfi_startproc simple` is refused, as the frame always begins from the
rules the set states.

Source: [`src/asm/cfi.mach`](../../../src/asm/cfi.mach)

Uses types from [`masc.asm.model`](model.md), [`masc.core.diagnostic`](../core/diagnostic.md).

| Type | | |
| :--- | :--- | :--- |
| [`Text`](#text) | `rec` | what the layer keeps |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the state of a layer over an object, no procedure open |
| [`layer`](#layer) | the layer of the call frame rows over the state `t`, which the caller keeps as long as the assembler |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOT_A_REGISTER` | `str` | `"a register is expected here"` |  |
| `NOT_A_BYTE` | `str` | `"a byte is expected here"` |  |
| `NOT_READ` | `str` | `"the table does not read this pointer encoding"` |  |
| `NEVER_ENDED` | `str` | `"the procedure is never ended"` |  |
| `NO_TABLE` | `str` | `` "`.eh_frame` or `.debug_frame` is expected here" `` |  |
| `NO_FUNCTION` | `str` | `"the procedure has no label where it starts, which mink's frame names its function by"` |  |
| `SIMPLE` | `str` | `"the procedure begins with no starting rules, and mink's frame always begins from the set's"` |  |
| `NOT_SIMPLE` | `str` | `` "`simple` or nothing is expected here" `` |  |

## Types

### Text

```mach
pub rec Text {
    site: opt[masc.core.diagnostic.Position];
}
```

what the layer keeps

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `opt[masc.core.diagnostic.Position]` | where the open procedure was started, none when none is open |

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

the layer of the call frame rows over the state `t`, which the caller keeps as long as the assembler

