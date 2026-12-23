[masc](../../README.md) / [isa](../README.md) / [spirv](README.md) / **source**

# masc.isa.spirv.source

the spir-v set's assembly source dialect

a statement is one line, `;` starts a comment, and the dialect has no directives: a module states its capabilities
and extensions as instructions of its own. OpCapability adds its capability and OpExtension its extension to the
selection the instructions after it are read under, so a module is read under what it declares. an extension masc's
catalog does not name gates none of its rows, so it widens nothing.

Source: [`src/isa/spirv/source.mach`](../../../../src/isa/spirv/source.mach)

Uses types from [`masc.core.source`](../../core/source.md), [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`parcel`](#parcel) | the bytes of the instruction at `at`, its lead word's count of words, one word where the count is zero, or the bytes left where they are fewer |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `masc.core.source.Source` | `source.Source{...}` |  |

## Functions

### parcel

```mach
pub fun parcel(ctx: *masc.core.state.Context, data: *u8, len: usize, at: usize) usize
```

the bytes of the instruction at `at`, its lead word's count of words, one word where the count is zero, or the bytes
left where they are fewer

| Parameter | |
| :--- | :--- |
| `ctx` | the context, unread |
| `data` | the bytes of the section |
| `len` | how many bytes `data` holds |
| `at` | the offset of the instruction's lead word |
| **returns** | the instruction's length in bytes, never past the `len` - `at` bytes left |

