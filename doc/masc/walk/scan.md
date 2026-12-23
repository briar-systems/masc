[masc](../README.md) / [walk](README.md) / **scan**

# masc.walk.scan

Source: [`src/walk/scan.mach`](../../../src/walk/scan.mach)

Uses types from [`masc.core.operand`](../core/operand.md), [`masc.core.requirement`](../core/requirement.md).

| Functions | |
| :--- | :--- |
| [`scan`](#scan) | the code of a typed stream read once in its own order, each instruction observed on the context's stream after it is read: how many values each type of its signature stands for, the blocks it opens, splits and closes, matched by their structure, the height of the operand stack below each block's params, and the blocks its depths name |

---

## Functions

### scan

```mach
pub fun scan(w: *Walk, store: *std.collections.vector.Vector[masc.core.operand.Value], alts: *std.collections.vector.Vector[masc.core.requirement.Alternative]) res[opt[Verdict], std.allocator.Error]
```

the code of a typed stream read once in its own order, each instruction observed on the context's stream after it is
read: how many values each type of its signature stands for, the blocks it opens, splits and closes, matched by
their structure, the height of the operand stack below each block's params, and the blocks its depths name

| Parameter | |
| :--- | :--- |
| **returns** | none when every instruction reads and every block opened closes in order, else why the code cannot be followed |

