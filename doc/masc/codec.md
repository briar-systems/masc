[masc](README.md) / **codec**

# masc.codec

the encode and decode walks over a row's fields, and decode dispatch

encoding admits each operand value into its encoded parts, refusing what
the row does not admit, then walks the fields in order and lets each kind
write its piece. decoding walks the same fields reading, then turns the
deposited parts back into values. both read one description, so they agree
by construction, and both refuse the forms a row's register constraints
reserve. a refused encode leaves the stream and the fixups as they
were, so a builder can try a mnemonic's rows in preference order.
decode finds its row through the codec's dispatch.

Source: [`src/codec.mach`](../../src/codec.mach)

Uses types from [`masc.core.constraint`](core/constraint.md), [`masc.core.dispatch`](core/dispatch.md), [`masc.core.field`](core/field.md), [`masc.core.inst`](core/inst.md), [`masc.core.operand`](core/operand.md), [`masc.core.register`](core/register.md), [`masc.core.requirement`](core/requirement.md), [`masc.core.row`](core/row.md), [`masc.core.state`](core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Decoded`](#decoded) | `rec` | a decoded instruction and the bytes it took |

| Functions | |
| :--- | :--- |
| [`unrepresentable`](#unrepresentable) | why `imm` cannot hold the operand value `v` whatever it excludes, none when it can |
| [`admits_value`](#admits_value) | whether `value` is one operand `desc` admits under `ctx`, by its shape alone, as a derived alias's own operand that no row holds, refused at operand `op` |
| [`fixed`](#fixed) | the register operand `op` of `r` must be, none when the row does not fix it |
| [`admits_operand`](#admits_operand) | whether operand `op` of `r` admits `value` under the context `ctx` as encode admits it, on its own, which is how an instruction is refused an operand of the wrong kind as it is built |
| [`unit_of`](#unit_of) | the grouping the walks test at under `ctx`: no group's length and no element width stated, and the least element width the codec's element quantity resolves to under the context |
| [`admits`](#admits) | whether `ins` is admitted under the context `ctx` as encode admits it, without encoding it, which is how the parser chooses among rows in the encoder's order of preference |
| [`encode`](#encode) | `ins` encoded onto `out`, its symbolic operands appended to `fixups`, a marker's after those fields hold |
| [`encode_admitted`](#encode_admitted) | `ins` encoded as `encode` encodes it when it admits it, which the caller knows it does, as a row selected under `ctx` or an instruction it admitted before: nothing is checked, and only what a field's kind refuses is refused |
| [`rewrite`](#rewrite) | the `len` bytes at `at` of `out`, an encoding of an instruction, written again as `shown` encodes under `ctx`, the same row holding a number where the encoding holds a symbol, as a field the linker relocates holds the distance the builder measured, so code read before the link goes where it will after |
| [`decode_row`](#decode_row) | one instruction of row `r` decoded from `data[at..len]` |
| [`decode`](#decode) | one instruction decoded from `data[at..len]`, its row found by the codec's dispatch |
| [`decode_grown`](#decode_grown) | one instruction decoded from `data[at..len]` as `decode` decodes it, into stores grown to what the instruction holds |

---

## Types

### Decoded

```mach
pub rec Decoded {
    inst: masc.core.inst.Inst;
    len:  usize;
}
```

a decoded instruction and the bytes it took

| Field | Type | |
| :--- | :--- | :--- |
| `inst` | `masc.core.inst.Inst` | the instruction, its values in the store the decode was given |
| `len` | `usize` | how many bytes it took |

## Functions

### unrepresentable

```mach
pub fun unrepresentable(imm: *masc.core.operand.Immediate, v: i64) opt[str]
```

why `imm` cannot hold the operand value `v` whatever it excludes, none when it can

### admits_value

```mach
pub fun admits_value(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, desc: *masc.core.operand.Operand, value: *masc.core.operand.Value, op: u8) err[masc.core.field.Refusal]
```

whether `value` is one operand `desc` admits under `ctx`, by its shape alone, as a derived alias's own operand that
no row holds, refused at operand `op`

### fixed

```mach
pub fun fixed(codec: *masc.core.dispatch.Codec, r: *masc.core.row.Row, op: u8) opt[masc.core.register.Id]
```

the register operand `op` of `r` must be, none when the row does not fix it

### admits_operand

```mach
pub fun admits_operand(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, r: *masc.core.row.Row, op: u8, value: *masc.core.operand.Value) err[masc.core.field.Refusal]
```

whether operand `op` of `r` admits `value` under the context `ctx` as encode admits it, on its own, which is how an
instruction is refused an operand of the wrong kind as it is built

### unit_of

```mach
pub fun unit_of(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context) masc.core.constraint.Grouping
```

the grouping the walks test at under `ctx`: no group's length and no element width stated, and the least element
width the codec's element quantity resolves to under the context

### admits

```mach
pub fun admits(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, ins: *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

whether `ins` is admitted under the context `ctx` as encode admits it, without encoding it, which is how the parser
chooses among rows in the encoder's order of preference

### encode

```mach
pub fun encode(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, ins: *masc.core.inst.Inst, out: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) res[usize, masc.core.field.Refusal]
```

`ins` encoded onto `out`, its symbolic operands appended to `fixups`, a marker's after those fields hold

| Parameter | |
| :--- | :--- |
| `ctx` | the context it is encoded under, which must admit the row, and whose view of the codec's register file admits its registers |
| **returns** | the instruction's length, or the refusal with out and fixups left as they were |

### encode_admitted

```mach
pub fun encode_admitted(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, ins: *masc.core.inst.Inst, out: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) res[usize, masc.core.field.Refusal]
```

`ins` encoded as `encode` encodes it when it admits it, which the caller knows it does, as a row selected under `ctx`
or an instruction it admitted before: nothing is checked, and only what a field's kind refuses is refused. an
instruction `encode` would refuse is the caller's bug, and encodes to whatever its fields make of it

### rewrite

```mach
pub fun rewrite(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, shown: *masc.core.inst.Inst, out: *std.collections.vector.Vector[u8], at: usize, len: usize, fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) err[masc.core.field.Refusal]
```

the `len` bytes at `at` of `out`, an encoding of an instruction, written again as `shown` encodes under `ctx`, the
same row holding a number where the encoding holds a symbol, as a field the linker relocates holds the distance the
builder measured, so code read before the link goes where it will after. the fixups of `shown` are not kept, and on a
refusal `out` is left as it was, as it is for an encoding of another length

### decode_row

```mach
pub fun decode_row(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, r: *masc.core.row.Row, data: *u8, len: usize, at: usize, store: *masc.core.operand.Value, cap: u32) res[Decoded, masc.core.field.Refusal]
```

one instruction of row `r` decoded from `data[at..len]`

| Parameter | |
| :--- | :--- |
| `ctx` | the context it is decoded under, which must admit the row, and whose view admits its registers |
| `store` | storage for the operand values, then for list members |
| `cap` | how many values store holds |
| **returns** | the instruction, its values in store, and its length, or the refusal |

### decode

```mach
pub fun decode(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, data: *u8, len: usize, at: usize, store: *masc.core.operand.Value, cap: u32, alts: *masc.core.field.Admissions) res[Decoded, masc.core.field.Refusal]
```

one instruction decoded from `data[at..len]`, its row found by the codec's dispatch

| Parameter | |
| :--- | :--- |
| `ctx` | the context it is decoded under, whose admitted rows are candidates and which the dispatch keys read |
| `store` | storage for the operand values, then for list members |
| `cap` | how many values store holds |
| `alts` | storage for the alternatives of the candidates the context does not admit, one slot per distinct alternative |
| **returns** | the first admitted candidate that decodes, or the first admitted candidate's refusal, or the requirements of every candidate when none is admitted. a candidate `store` is too small for ends the walk with what the store must hold, so a later candidate never stands in for one that fits a larger store, and `alts` too small for the requirements refuses with what it must hold |

### decode_grown

```mach
pub fun decode_grown(codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, data: *u8, len: usize, at: usize, store: *std.collections.vector.Vector[masc.core.operand.Value], alts: *std.collections.vector.Vector[masc.core.requirement.Alternative]) res[Decoded, masc.core.field.Refusal]
```

one instruction decoded from `data[at..len]` as `decode` decodes it, into stores grown to what the instruction holds

| Parameter | |
| :--- | :--- |
| `store` | the operand values and then the list members, grown and the decode retried when it holds too few, its values valid until the next decode into it |
| `alts` | the alternatives of the candidates the context does not admit, grown and the decode retried when it holds too few, the requirements a refusal names valid until the next decode into it |
| **returns** | the instruction or the refusal as `decode` gives them, one of a store's size only when it states a need the store already holds |

