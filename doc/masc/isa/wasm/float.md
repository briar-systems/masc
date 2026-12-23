[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **float**

# masc.isa.wasm.float

wasm's float constants, read from text and written back

the text spells a float as a decimal, a hexadecimal float `0x1.8p+3`, `inf`, `nan` for the canonical nan or
`nan:0x` and its payload, each signed, with `_` between digits (WebAssembly Specification release 3.0, tag wg-3.0,
6.1-text.values.spectec, Tfloat). a decimal and a hexadecimal float are each read by std's parse and rounded once to
the nearest of the float's own format, ties to even, and one that rounds to infinity is refused. a float is written
as the hexadecimal float of its bits, so it reads back to them.

Source: [`src/isa/wasm/float.mach`](../../../../src/isa/wasm/float.mach)

| Functions | |
| :--- | :--- |
| [`read`](#read) | the bits of the float of `bits` the `len` bytes of `text` spell |
| [`write`](#write) | the float of `bits` whose bits are `v` written onto `out`, as a hexadecimal float, `inf` or a nan, nothing for a width wasm has no float of |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MALFORMED` | `str` | `"malformed float constant"` |  |
| `RANGE` | `str` | `"float constant out of range"` |  |
| `PAYLOAD` | `str` | `"nan payload is 0 or wider than the float's fraction"` |  |
| `LONG` | `str` | `"float constant longer than 1024 bytes"` |  |
| `WIDTH` | `str` | `"float width is neither 32 nor 64 bits"` |  |
| `MAX_TEXT` | `usize` | `1024` | the longest float constant read, its `_` removed (limit): an f64's exact decimal is at most 767 significant digits |

## Functions

### read

```mach
pub fun read(text: *u8, len: usize, bits: u32) res[u64, str]
```

the bits of the float of `bits` the `len` bytes of `text` spell

### write

```mach
pub fun write(out: *std.collections.vector.Vector[u8], v: u64, bits: u32)
```

the float of `bits` whose bits are `v` written onto `out`, as a hexadecimal float, `inf` or a nan, nothing for a
width wasm has no float of

