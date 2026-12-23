[masc](README.md) / **emit**

# masc.emit

the instruction-level api: code emitted one instruction at a time by row and operands

mirl hands masc its code through this api, in memory, into the sections of
a `masc.build` builder, which hands back mink's neutral object. an opcode is
a row of the set's catalog, reached by its generated handle or its key. the
caller fills an instruction, its row and its operand values in the row's
order, and `put` or `sequence` checks it as it is written, so a refusal
writes nothing. a symbolic operand names a label of the builder and becomes
a fixup there.

an instruction is written alone or as one sequence. a sequence is written
all or none, and when it holds a symbol in the form its relocations fix, so
a pair one relocation covers, as risc-v's call, is a sequence: the builder
refuses the pair's first instruction alone, and attaches the marker the
set's span states, so a pair built here writes what the set's pseudo
instruction writes. labels, sections, alignment and data are the builder's
own calls.

the listing of what was emitted is `masc.emit.listing`'s. nothing here
names an architecture.

Source: [`src/emit.mach`](../../src/emit.mach)

Uses types from [`masc.build.refusal`](build/refusal.md), [`masc.build.state`](build/state.md), [`masc.core.relax`](core/relax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Instruction`](#instruction) | `rec` | an instruction to write, which its caller fills |

| Functions | |
| :--- | :--- |
| [`put`](#put) | `ins` written at the cursor of the current section, in the shortest form the selection admits unless its form asks for its exact one |
| [`sequence`](#sequence) | the `count` instructions at `steps` written at the cursor of the current section as one sequence, all or none, in the form its relocations fix when it holds a symbol |
| [`spell`](#spell) | why `r` was refused spelled onto `out`: its message, and what the selection lacks when it names a requirement, worded by `unmet.spell_because` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SHORT` | `str` | `"instruction given fewer operands than its row has"` |  |

## Types

### Instruction

```mach
pub rec Instruction {
    step:  masc.core.relax.Emitted;
    given: u32;
}
```

an instruction to write, which its caller fills

| Field | Type | |
| :--- | :--- | :--- |
| `step` | `masc.core.relax.Emitted` | its row, its marker, its form, PREFERRED for the set's preference, and its operand values in the row's order, value.none for an optional operand that is absent |
| `given` | `u32` | how many of the values are filled, which `put` and `sequence` hold to the row's operand count |

## Functions

### put

```mach
pub fun put(b: *masc.build.state.Builder, ins: *Instruction) err[masc.build.refusal.Refusal]
```

`ins` written at the cursor of the current section, in the shortest form the selection admits unless its form asks
for its exact one

### sequence

```mach
pub fun sequence(b: *masc.build.state.Builder, steps: *Instruction, count: u32) err[masc.build.refusal.Refusal]
```

the `count` instructions at `steps` written at the cursor of the current section as one sequence, all or none,
in the form its relocations fix when it holds a symbol

### spell

```mach
pub fun spell(b: *masc.build.state.Builder, r: *masc.build.refusal.Refusal, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

why `r` was refused spelled onto `out`: its message, and what the selection lacks when it names a requirement,
worded by `unmet.spell_because`

