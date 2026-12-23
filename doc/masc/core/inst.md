[masc](../README.md) / [core](README.md) / **inst**

# masc.core.inst

the encoded instruction value: a row and its operand values

the builder, the printer and the decoder share this one value, so what is
printed is what was encoded and what decodes is what prints.

Source: [`src/core/inst.mach`](../../../src/core/inst.mach)

Uses types from [`masc.core.form`](form.md), [`masc.core.operand`](operand.md), [`masc.core.row`](row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Inst`](#inst) | `rec` | one instruction |

---

## Types

### Inst

```mach
pub rec Inst {
    row:    *masc.core.row.Row;
    values: *masc.core.operand.Value;
    count:  u32;
    form:   masc.core.form.Form;
}
```

one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | the row it encodes |
| `values` | `*masc.core.operand.Value` | its operand values, one per operand of the row |
| `count` | `u32` | how many values there are |
| `form` | `masc.core.form.Form` | its encoding form, PREFERRED for the set's preference |

