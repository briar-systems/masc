[masc](../README.md) / [disasm](README.md) / **pairs**

# masc.disasm.pairs

Source: [`src/disasm/pairs.mach`](../../../src/disasm/pairs.mach)

| Functions | |
| :--- | :--- |
| [`pair`](#pair) | the sequence at `at` that binds the label `d.here` at its first instruction itself, as `lla a0, x` binds the label its `%pcrel_lo` names, written by the first spelling of the syntax that reads back to its bytes and relocations under the modes in force or, after the dialect's directive that sets it, under another value of one mode, as `la` loads from the global offset table under pic |

---

## Functions

### pair

```mach
pub fun pair(d: *Disasm, section: u32, data: *u8, len: usize, at: u64, limit: u64) res[u64, mink.base.fail.Fail]
```

the sequence at `at` that binds the label `d.here` at its first instruction itself, as `lla a0, x` binds the label
its `%pcrel_lo` names, written by the first spelling of the syntax that reads back to its bytes and relocations under
the modes in force or, after the dialect's directive that sets it, under another value of one mode, as `la` loads
from the global offset table under pic. answering how many bytes it takes, 0 when none reads back

