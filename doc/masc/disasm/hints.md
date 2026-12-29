[masc](../README.md) / [disasm](README.md) / **hints**

# masc.disasm.hints

the linker hints of an object, stated as a directive each that names labels before the instructions

Source: [`src/disasm/hints.mach`](../../../src/disasm/hints.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`count`](#count) | how many hints of object `o` the text of the dialect `d` states |
| [`anchors`](#anchors) | an anchor stated before each instruction a hint names |
| [`written`](#written) | the directive of every hint the text states, in the object's order |

---

## Functions

### count

```mach
pub fun count(d: *masc.format.dialect.Dialect, o: *mink.model.object.Object) u64
```

how many hints of object `o` the text of the dialect `d` states

### anchors

```mach
pub fun anchors(d: *Disasm) err[mink.base.fail.Fail]
```

an anchor stated before each instruction a hint names

### written

```mach
pub fun written(d: *Disasm)
```

the directive of every hint the text states, in the object's order

