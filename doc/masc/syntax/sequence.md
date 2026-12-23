[masc](../README.md) / [syntax](README.md) / **sequence**

# masc.syntax.sequence

sequence spellings: several instructions read and written as one statement

a sequence spelling states its instructions as steps, each operand taken
from an operand of the spelling, a symbol of it given a fixup kind, a fixed
register or a fixed value. `spells` reads the spelling's operands back out
of instructions, which is how the printer chooses one, and `expand` writes
the instructions from its operands, which is how the parser and a set's
pseudo instructions build them. both read the one table. a step's part
may name the label at the sequence's first instruction, which the caller
knows by its handle: the parser's is core_syntax.OWN, which the assembler
binds to a label there spelled by the syntax's own stem, and a printer
that knows no label there spells no such sequence.

Source: [`src/syntax/sequence.mach`](../../../src/syntax/sequence.mach)

Uses types from [`masc.core.inst`](../core/inst.md), [`masc.core.operand`](../core/operand.md), [`masc.core.relax`](../core/relax.md), [`masc.core.row`](../core/row.md), [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`spells`](#spells) | whether the `count` instructions at `steps` are what `q` spells, its operands into `values` |
| [`expand`](#expand) | the instructions `q` spells with its operands `values`, into `out` |
| [`first_of`](#first_of) | the first spelling of `syntax` whose first step is row `r` or a row after it, a binary search of the spellings, in their order, len when none is |

---

## Functions

### spells

```mach
pub fun spells(q: *masc.core.syntax.Sequence, steps: *masc.core.inst.Inst, count: u32, here: u32, values: *masc.core.operand.Value) bool
```

whether the `count` instructions at `steps` are what `q` spells, its operands into `values`

| Parameter | |
| :--- | :--- |
| `here` | the handle of the label at the first instruction, operand.NO_SYMBOL when the caller knows none |

### expand

```mach
pub fun expand(q: *masc.core.syntax.Sequence, values: *masc.core.operand.Value, here: u32, out: *masc.core.relax.Expansion) bool
```

the instructions `q` spells with its operands `values`, into `out`

| Parameter | |
| :--- | :--- |
| `here` | the handle of the label at the first instruction, which a part naming it takes |
| **returns** | whether every symbol operand a step gives a fixup kind holds a symbol of no specifier, and `here` is a handle when a part names it |

### first_of

```mach
pub fun first_of(syntax: *masc.core.syntax.Syntax, rows: masc.core.row.Rows, r: *masc.core.row.Row) u32
```

the first spelling of `syntax` whose first step is row `r` or a row after it, a binary search of the spellings, in their
order, len when none is. the caller checks the spelling's first row is `r`

