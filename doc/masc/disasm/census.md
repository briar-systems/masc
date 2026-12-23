[masc](../README.md) / [disasm](README.md) / **census**

# masc.disasm.census

what the object's sections are asked about, counted once

the passes ask of each section which symbols and relocations it holds, who else has its group or a symbol's name,
and whether it is the first of its key. `survey` reads the sections, symbols and relocations once and answers each
from an index, so the disassembly grows with the object and not with its square. a list is chained through the
symbols it holds, a symbol's index plus one naming it and 0 ending the list.

Source: [`src/disasm/census.mach`](../../../src/disasm/census.mach)

| Functions | |
| :--- | :--- |
| [`init`](#init) | a census of nothing yet, which `dnit` releases |
| [`dnit`](#dnit) | the census `c`'s storage given back |
| [`survey`](#survey) | the census of `d`'s object, before any pass asks of it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SCATTERED` | `u32` | `0xFFFF_FFFF` | the home of a name whose placed symbols lie in more than one section |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Census
```

a census of nothing yet, which `dnit` releases

### dnit

```mach
pub fun dnit(c: *Census)
```

the census `c`'s storage given back

### survey

```mach
pub fun survey(d: *Disasm) err[mink.base.fail.Fail]
```

the census of `d`'s object, before any pass asks of it

