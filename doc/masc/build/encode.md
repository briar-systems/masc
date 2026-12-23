[masc](../README.md) / [build](README.md) / **encode**

# masc.build.encode

the encoding of a settled layout: every fragment's bytes, the relocations it needs and the differences it measures

a datum, a symbol's address or distance as data, folds or relocates
by the rule an instruction's fixup does. a difference of labels is a
deferred value: whatever the source has placed when it is written, the
layout measures it once both labels are placed, and it folds, relocates by
the set's pair for its encoding or is refused at finish naming its label. a
fixed-width one is its width long, and a leb128 starts empty and is as
long as its value needs, measured each pass.
a leb128 only grows, padded with continuation bytes when its value shrinks,
so it settles with the instructions and adds at most a leb128's longest to
the bound of passes. code alignment after an
instruction the linker may resize pads its worst case and carries the set's
realign marker, so the linker can shrink it back. a fixup whose relocation
covers instructions after its own, as a call pair's, is written only in a
sequence that holds them, with the marker the set's span states beside it.

Source: [`src/build/encode.mach`](../../../src/build/encode.mach)

Uses types from [`masc.core.row`](../core/row.md).

| Functions | |
| :--- | :--- |
| [`bias`](#bias) | what a relocation of kind `kind` adds to the symbol's addend for the field `offset` bytes into a step of row `r` and `length` bytes that operand `k` fixes: for a distance from the program counter the field's offset from the operand's anchor, since the relocation's place is the field, as R_X86_64_PC32 `ext - 4` for a field two bytes into a six byte instruction, else nothing |
| [`aim`](#aim) | a relocation of kind `kind` at `offset` of section `s` naming what label `id` plus `addend` stands for |
| [`lay`](#lay) | every section laid out until no instruction or leb128 grows, the pass that settles leaving every section's bytes, relocations and encoded instructions when `keep` |

---

## Functions

### bias

```mach
pub fun bias(r: *masc.core.row.Row, length: usize, k: usize, offset: usize, kind: *mink.model.reloc.Kind) i64
```

what a relocation of kind `kind` adds to the symbol's addend for the field `offset` bytes into a step of row `r` and
`length` bytes that operand `k` fixes: for a distance from the program counter the field's offset from the operand's
anchor, since the relocation's place is the field, as R_X86_64_PC32 `ext - 4` for a field two bytes into a six byte
instruction, else nothing

### aim

```mach
pub fun aim(b: *Builder, s: u32, offset: u64, kind: *mink.model.reloc.Kind, id: u32, addend: i64) err[Refusal]
```

a relocation of kind `kind` at `offset` of section `s` naming what label `id` plus `addend` stands for

### lay

```mach
pub fun lay(b: *Builder, keep: bool) err[Refusal]
```

every section laid out until no instruction or leb128 grows, the pass that settles leaving every section's bytes,
relocations and encoded instructions when `keep`. an instruction only grows, by a longer form, and grows at most as
often as its row's chain of relaxations is long, and a leb128 only grows, at most to its longest, so the passes are
bounded by one more than the sum of those chains and of each leb128's longest, and a layout past the bound is
refused. each pass encodes its fragments as it settles them until one grows, and an encoding refused before then
refuses the layout only when no fragment grows after it

