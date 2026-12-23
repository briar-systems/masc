[masc](../README.md) / [disasm](README.md) / **bridges**

# masc.disasm.bridges

Source: [`src/disasm/bridges.mach`](../../../src/disasm/bridges.mach)

| Functions | |
| :--- | :--- |
| [`split_file`](#split_file) | the file's split stated after its sections where one of them is split and the format holds a split for the whole file, as mach-o's `.subsections_via_symbols` (mach-o/loader.h, MH_SUBSECTIONS_VIA_SYMBOLS), which its reader gives every section it splits |
| [`bridges`](#bridges) | every bridge of the object, after every section, in the section the dialect states bridges in: a symbol index of the symbol it serves, one of its thunk and the four-byte type word of its role, which the assembler reads back into the same bridges |

---

## Functions

### split_file

```mach
pub fun split_file(d: *Disasm)
```

the file's split stated after its sections where one of them is split and the format holds a split for the whole
file, as mach-o's `.subsections_via_symbols` (mach-o/loader.h, MH_SUBSECTIONS_VIA_SYMBOLS), which its reader gives
every section it splits

### bridges

```mach
pub fun bridges(d: *Disasm) err[mink.base.fail.Fail]
```

every bridge of the object, after every section, in the section the dialect states bridges in: a symbol index of
the symbol it serves, one of its thunk and the four-byte type word of its role, which the assembler reads back into
the same bridges

