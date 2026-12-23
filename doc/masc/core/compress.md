[masc](../README.md) / [core](README.md) / **compress**

# masc.core.compress

the compressions of an instruction set

a compression names a base row and a shorter row that encodes the same
instruction when its values fit: risc-v's `addi rd, rd, imm` becomes
`c.addi rd, imm` when the selection holds C or Zca. each operand of the
shorter row takes its value from an operand of the base row or a fixed
register, and the base row's values must satisfy the conditions the shorter
row fixes, as `addi`'s source being its destination. whether the values fit
the shorter row's ranges is the shorter row's own check, so a compression
states only the shape, and the selection decides whether the row exists. a
base row may have several, tried in the order given, which is the order of
the encoder's preference.

a symbolic value is compressed only where the layout can grow it back: it
is the target of a relative operand of the shorter row that the set's
relaxations grow, named bare, with no addend or specifier, as
`beq a0, zero, label` compresses to `c.beqz` and relaxes back to beq when
the label is out of reach.
whether the target is in reach is the layout's to decide, and a target out
of reach or only the linker knows grows the shorter row through its
relaxations. every other symbolic value is never compressed, since its size
is the linker's.

Source: [`src/core/compress.mach`](../../../src/core/compress.mach)

Uses types from [`masc.core.dispatch`](dispatch.md), [`masc.core.inst`](inst.md), [`masc.core.relax`](relax.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Origin`](#origin) | `tag` | where an operand of the shorter row takes its value from |
| [`Extension`](#extension) | `rec` | an operand of the base row, its value taken as a number of `bits` bits and sign extended |
| [`Origins`](#origins) | `rec` | origins as a pointer to static origins and a count, one per operand of the shorter row |
| [`Need`](#need) | `tag` | what an operand of the base row must hold |
| [`Condition`](#condition) | `rec` | a condition on the base row's values |
| [`Conditions`](#conditions) | `rec` | conditions as a pointer to static conditions and a count |
| [`Compression`](#compression) | `rec` | one compression |
| [`Compressions`](#compressions) | `rec` | compressions as a pointer to static compressions and a count, in ascending order of base row and then in preference order |
| [`Shortening`](#shortening) | `rec` | the shorter forms a view admits for the steps of a longer form, which hold no symbol the layout could grow |
| [`Expansions`](#expansions) | `rec` | a set's compressions indexed by their shorter row, so the ones to a row are found without a scan |

| Functions | |
| :--- | :--- |
| [`compress`](#compress) | the shorter form of `ins`, a value of a base row, under the context `ctx` |
| [`shorten`](#shorten) | `sh` as the shortening a longer form's steps are written by |
| [`expansions`](#expansions-1) | the index of compressions `all` of the codec's rows by shorter row, built once by counting each row's, false when memory runs out with nothing held |
| [`dnit`](#dnit) | the index `e` given back |
| [`expand`](#expand) | the instruction `packed`, of a shorter row, written as the base row a compression shortens to that row, into `out`: each base value taken back from the shorter row's operand its origin names, or from what a condition fixes it to, by the first compression to the row, found through `index`, whose base instruction the selection admits and compresses back to `packed` under `ctx`, as `c.addi a0, 1` is written `addi a0, a0, 1` |
| [`written`](#written) | the operands of the instruction `packed` as it was written, before compression: for each operand of the base row `expand` writes it as, the operand of `packed` it takes its value through, field.NO_OPERAND for one no operand of `packed` carries, into `out`, one per operand of the base row and row.MAX_OPERANDS at most |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_ORIGINS` | `Origins` | `Origins{...}` | no origin |
| `NO_CONDITIONS` | `Conditions` | `Conditions{...}` | no condition, so every value meets it |
| `NO_COMPRESSIONS` | `Compressions` | `Compressions{...}` | the compressions of a set with none |

## Types

### Origin

```mach
pub tag Origin: u8 {
    operand:  u8;
    register: u32;
    extended: Extension;
}
```

where an operand of the shorter row takes its value from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | this operand of the base row |
| `register` | `u32` | the register at this row of the file |
| `extended` | `Extension` | this operand of the base row, its number sign extended from the bits given |

### Extension

```mach
pub rec Extension {
    operand: u8;
    bits:    u8;
}
```

an operand of the base row, its value taken as a number of `bits` bits and sign extended

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand of the base row |
| `bits` | `u8` | how many low bits of its number are taken |

### Origins

```mach
pub rec Origins {
    at:  *Origin;
    len: u32;
}
```

origins as a pointer to static origins and a count, one per operand of the shorter row

### Need

```mach
pub tag Need: u8 {
    operand:   u8;
    register:  u32;
    immediate: i64;
}
```

what an operand of the base row must hold

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the same value as this operand of the base row |
| `register` | `u32` | the register at this row of the file |
| `immediate` | `i64` | this number |

### Condition

```mach
pub rec Condition {
    operand: u8;
    needs:   Need;
}
```

a condition on the base row's values

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand of the base row |
| `needs` | `Need` | what it must hold |

### Conditions

```mach
pub rec Conditions {
    at:  *Condition;
    len: u32;
}
```

conditions as a pointer to static conditions and a count

### Compression

```mach
pub rec Compression {
    base:   u32;
    packed: u32;
    from:   Origins;
    when:   Conditions;
}
```

one compression

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `u32` | the row compressed, by its index in the set's rows |
| `packed` | `u32` | the shorter row, by its index |
| `from` | `Origins` | where each operand of the shorter row takes its value from |
| `when` | `Conditions` | what the base row's values must hold |

### Compressions

```mach
pub rec Compressions {
    at:  *Compression;
    len: u32;
}
```

compressions as a pointer to static compressions and a count, in ascending order of base row and then in preference order

### Shortening

```mach
pub rec Shortening {
    codec: *masc.core.dispatch.Codec;
    all:   Compressions;
    ctx:   *masc.core.state.Context;
}
```

the shorter forms a view admits for the steps of a longer form, which hold no symbol the layout could grow

| Field | Type | |
| :--- | :--- | :--- |
| `codec` | `*masc.core.dispatch.Codec` | the set's codec |
| `all` | `Compressions` | the set's compressions |
| `ctx` | `*masc.core.state.Context` | the context the form is written under |

### Expansions

```mach
pub rec Expansions {
    starts: std.collections.vector.Vector[u32];
    order:  std.collections.vector.Vector[u32];
}
```

a set's compressions indexed by their shorter row, so the ones to a row are found without a scan

| Field | Type | |
| :--- | :--- | :--- |
| `starts` | `std.collections.vector.Vector[u32]` | per row of the codec and one past the last, where its compressions start in `order` |
| `order` | `std.collections.vector.Vector[u32]` | the compressions' indices grouped by shorter row, each group in the order the set gives them |

## Functions

### compress

```mach
pub fun compress(codec: *masc.core.dispatch.Codec, all: Compressions, grows: masc.core.relax.Relaxations, ctx: *masc.core.state.Context, ins: *masc.core.inst.Inst, out: *masc.core.relax.Emitted) bool
```

the shorter form of `ins`, a value of a base row, under the context `ctx`

| Parameter | |
| :--- | :--- |
| `all` | the set's compressions |
| `grows` | the relaxations the layout grows a shorter row by, which decide what symbolic value is compressed, relax.NO_RELAXATIONS for none |
| `out` | the shorter instruction, its row and values |
| **returns** | whether the base row has a compression whose conditions hold and whose row the selection admits and takes the values, never for an instruction its form asks to be written exact |

### shorten

```mach
pub fun shorten(sh: *Shortening) masc.core.relax.Shorten
```

`sh` as the shortening a longer form's steps are written by

### expansions

```mach
pub fun expansions(a: *std.allocator.Allocator, codec: *masc.core.dispatch.Codec, all: Compressions, out: *Expansions) bool
```

the index of compressions `all` of the codec's rows by shorter row, built once by counting each row's, false when
memory runs out with nothing held

### dnit

```mach
pub fun dnit(e: *Expansions)
```

the index `e` given back

### expand

```mach
pub fun expand(codec: *masc.core.dispatch.Codec, all: Compressions, index: *Expansions, grows: masc.core.relax.Relaxations, ctx: *masc.core.state.Context, packed: *masc.core.inst.Inst, out: *masc.core.relax.Emitted) bool
```

the instruction `packed`, of a shorter row, written as the base row a compression shortens to that row, into `out`:
each base value taken back from the shorter row's operand its origin names, or from what a condition fixes it to,
by the first compression to the row, found through `index`, whose base instruction the selection admits and
compresses back to `packed` under `ctx`, as `c.addi a0, 1` is written `addi a0, a0, 1`

| Parameter | |
| :--- | :--- |
| `grows` | the relaxations that decide which symbolic value is compressed, as `compress` takes them |
| **returns** | whether one does, never for an instruction its form asks to be written exact |

### written

```mach
pub fun written(codec: *masc.core.dispatch.Codec, all: Compressions, index: *Expansions, grows: masc.core.relax.Relaxations, ctx: *masc.core.state.Context, packed: *masc.core.inst.Inst, out: *u8)
```

the operands of the instruction `packed` as it was written, before compression: for each operand of the base row
`expand` writes it as, the operand of `packed` it takes its value through, field.NO_OPERAND for one no operand of
`packed` carries, into `out`, one per operand of the base row and row.MAX_OPERANDS at most. an instruction that does
not expand was written as it is, each operand its own. a caller names an operand of the instruction it built, which
the builder may have compressed, and this finds it in the instruction decoded

| Parameter | |
| :--- | :--- |
| `grows` | the relaxations that decide which symbolic value is compressed, as `compress` takes them |

