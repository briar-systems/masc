[masc](../README.md) / [disasm](README.md) / **index**

# masc.disasm.index

Source: [`src/disasm/index.mach`](../../../src/disasm/index.mach)

| Functions | |
| :--- | :--- |
| [`index`](#index) | the anchors, labels, relocations and bindings indexed in place order |
| [`pair_label`](#pair_label) | the label at `at` of section `section` a sequence there may bind itself, as `lla` binds the label its `%pcrel_lo` names, operand.NO_SYMBOL for none: an anchor, or a local symbol of no type or size the syntax's own stem spells, as the assembler made it, that one relocation alone names, so the text read back binds a label of its own there |

---

## Functions

### index

```mach
pub fun index(d: *Disasm) err[mink.base.fail.Fail]
```

the anchors, labels, relocations and bindings indexed in place order

### pair_label

```mach
pub fun pair_label(d: *Disasm, section: u32, at: u64) u32
```

the label at `at` of section `section` a sequence there may bind itself, as `lla` binds the label its `%pcrel_lo`
names, operand.NO_SYMBOL for none: an anchor, or a local symbol of no type or size the syntax's own stem spells, as
the assembler made it, that one relocation alone names, so the text read back binds a label of its own there

