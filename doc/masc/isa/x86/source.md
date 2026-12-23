[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **source**

# masc.isa.x86.source

the source dialect of x86

a comment runs from `#` to the end of its line and `;` ends a statement. `.align` takes bytes, and `.word` is two
bytes. the code width is the width axis of the set's state, which `.code16`, `.code32` and `.code64` switch within an
object. `.isa` states the selection whole, as `.isa x86-64-v3,avx2`, so a listing restates a view wider than the
file's selection, as a function's `#[extensions]` make

an x86 instruction's length is its encoding's, which no first byte states, so the parcel undecodable code is stepped
over in is one byte, as the processor resumes at the next

Source: [`src/isa/x86/source.mach`](../../../../src/isa/x86/source.mach)

Uses types from [`masc.core.source`](../../core/source.md), [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`parcel`](#parcel) | the code at `at` as one byte |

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

the code at `at` as one byte

