[masc](../README.md) / [tool](README.md) / **object**

# masc.tool.object

objects written as files, through mink's format registry

masc builds mink's neutral object and never a format of its own: an
object becomes a file through the format registry's `from_neutral` and
`save`, and a module a dialect's text states whole is the bytes the
format writes of it, saved as they are. reading a file back is the disassembler's, `masc.disasm`'s
`read` and `file_init`. the format facts masc owns, those of the format's assembly dialect,
are `masc.format.dialect`'s.

Source: [`src/tool/object.mach`](../../../src/tool/object.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`dialect_of`](#dialect_of) | the assembly dialect of `f` for `arch`, refused naming the format where masc states none |
| [`save`](#save) | `o` written as a file of format `f` of `formats` at `path` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FORMAT` | `str` | `"format"` | the part a refusal of a format names |

## Functions

### dialect_of

```mach
pub fun dialect_of(f: *mink.catalog.format.Format, arch: *mink.catalog.arch.Arch) res[*masc.format.dialect.Dialect, mink.base.fail.Fail]
```

the assembly dialect of `f` for `arch`, refused naming the format where masc states none

### save

```mach
pub fun save(formats: *mink.format.registry.Registry, a: *std.allocator.Allocator, o: *mink.model.object.Object, f: *mink.catalog.format.Format, path: str) err[mink.base.fail.Fail]
```

`o` written as a file of format `f` of `formats` at `path`

