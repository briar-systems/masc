[masc](../README.md) / [syntax](README.md) / **print**

# masc.syntax.print

the instruction printer: an encoded instruction value written in a syntax

the printer writes a value by the preferred alias of its row that applies
to it, or by its row's template when none does, so `masc.syntax.parse`
reads the text back to the same value.

Source: [`src/syntax/print.mach`](../../../src/syntax/print.mach)

Uses types from [`masc.core.field`](../core/field.md), [`masc.core.inst`](../core/inst.md), [`masc.core.row`](../core/row.md), [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`row_index`](#row_index) | the index of `r` among the codec's rows, the row count for a row that is not one of them |
| [`as_alias`](#as_alias) | `ins`, a value of the base row of alias `a`, appended as that alias |
| [`instruction`](#instruction) | `ins` appended to the writer's output in its syntax, by the preferred alias that applies or by its row, after what the syntax writes before it and the markers of its form |
| [`preferred`](#preferred) | the alias of `ins`'s row the printer writes it by: the admitted one of highest preference that applies, nil when it writes the row's own template |
| [`first_alias`](#first_alias) | the index of the first alias of the row at `index` in `s`'s aliases, where the next row's would start when it has none |
| [`form`](#form) | `ins` appended to the writer's output by its row's own template, whatever alias would apply, after what the syntax writes before it and the markers of its form |
| [`templated`](#templated) | `ins` appended to the writer's output by `template`, as a format of a source dialect's instruction directive spells its operands after the directive |
| [`sequence`](#sequence) | the `count` instructions at `steps` appended as one statement, by the first sequence spelling of the syntax that spells them and holds under the writer's modes |

---

## Functions

### row_index

```mach
pub fun row_index(w: *masc.core.syntax.Writer, r: *masc.core.row.Row) u32
```

the index of `r` among the codec's rows, the row count for a row that is not one of them

### as_alias

```mach
pub fun as_alias(w: *masc.core.syntax.Writer, a: *masc.core.syntax.Alias, ins: *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

`ins`, a value of the base row of alias `a`, appended as that alias

| Parameter | |
| :--- | :--- |
| **returns** | ok, or the refusal of an alias that does not apply or a value nothing spells, with the output left as it was |

### instruction

```mach
pub fun instruction(w: *masc.core.syntax.Writer, ins: *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

`ins` appended to the writer's output in its syntax, by the preferred alias that applies or by its row, after what
the syntax writes before it and the markers of its form

| Parameter | |
| :--- | :--- |
| **returns** | ok, or the refusal of a value nothing spells, with the output left as it was |

### preferred

```mach
pub fun preferred(w: *masc.core.syntax.Writer, ins: *masc.core.inst.Inst) *masc.core.syntax.Alias
```

the alias of `ins`'s row the printer writes it by: the admitted one of highest preference that applies, nil when it
writes the row's own template

### first_alias

```mach
pub fun first_alias(s: *masc.core.syntax.Syntax, index: u32) u32
```

the index of the first alias of the row at `index` in `s`'s aliases, where the next row's would start when it has none

### form

```mach
pub fun form(w: *masc.core.syntax.Writer, ins: *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

`ins` appended to the writer's output by its row's own template, whatever alias would apply, after what the syntax
writes before it and the markers of its form

| Parameter | |
| :--- | :--- |
| **returns** | ok, or the refusal of a value nothing spells, with the output left as it was |

### templated

```mach
pub fun templated(w: *masc.core.syntax.Writer, template: str, ins: *masc.core.inst.Inst) err[masc.core.field.Refusal]
```

`ins` appended to the writer's output by `template`, as a format of a source dialect's instruction directive spells
its operands after the directive

| Parameter | |
| :--- | :--- |
| **returns** | ok, or the refusal of a value nothing spells, with the output left as it was |

### sequence

```mach
pub fun sequence(w: *masc.core.syntax.Writer, steps: *masc.core.inst.Inst, count: u32, here: u32) res[bool, masc.core.field.Refusal]
```

the `count` instructions at `steps` appended as one statement, by the first sequence spelling of the syntax that spells
them and holds under the writer's modes

| Parameter | |
| :--- | :--- |
| `here` | the handle of the label at the first instruction, operand.NO_SYMBOL when the caller knows none |
| **returns** | whether one does, with the output as it was when none does or its spelling is refused |

