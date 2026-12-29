[masc](../README.md) / [build](README.md) / **hint**

# masc.build.hint

linker hints: the instructions a compiler built to be shortened together once a link knows their targets

`state` names the instructions of one by the labels before them, and `record` states each on the finished object as
the fact its dialect names (`masc.format.dialect.Hints`), at the places the layout gave the labels.

Source: [`src/build/hint.mach`](../../../src/build/hint.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`state`](#state) | the instructions at `labels` stated as ones a link may shorten together |
| [`count`](#count) | how many hints the source stated |
| [`at`](#at) | hint `i`, which `count` bounds, in the order stated |
| [`record`](#record) | every hint stated on `o`, each instruction's section and the offset the layout placed its label at |

---

## Functions

### state

```mach
pub fun state(b: *Builder, kind: *masc.format.dialect.Hint, labels: *Label, count: u32) err[Refusal]
```

the instructions at `labels` stated as ones a link may shorten together

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `kind` | what the instructions form, a row of the builder's dialect |
| `labels` | a label placed before each, in the order the kind names them |
| `count` | how many labels there are |
| **returns** | the refusal of a format or architecture with no hints, or of more or fewer labels than the kind names |

### count

```mach
pub fun count(b: *Builder) usize
```

how many hints the source stated

### at

```mach
pub fun at(b: *Builder, i: usize) Hint
```

hint `i`, which `count` bounds, in the order stated

### record

```mach
pub fun record(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every hint stated on `o`, each instruction's section and the offset the layout placed its label at

| Parameter | |
| :--- | :--- |
| `b` | the builder, laid out |
| `o` | its object |
| **returns** | the refusal of a label no section holds |

