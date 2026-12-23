[masc](../README.md) / [syntax](README.md) / **float**

# masc.syntax.float

floating point literals: reading one and rounding it to an encoding

`float_literal` reads the text of a literal, `float_bits` rounds it to an ieee 754 format and `encoded_bits` to an
`Encoding`, a format whose exponent field of all ones may be spent otherwise, as ocp float8's. a printer reads a
pattern back through `as_ieee`. the assembler's directives and spir-v's literal operands read and round through here,
so every float rounds once, from its text.

Source: [`src/syntax/float.mach`](../../../src/syntax/float.mach)

Uses types from [`masc.core.syntax`](../core/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`FloatForm`](#floatform) | `tag` | what a floating point literal spells |
| [`Float`](#float) | `rec` | a floating point literal as read, its rounding left to the width the directive writes |
| [`Specials`](#specials) | `def` | how a float encoding spends the patterns ieee 754 gives its exponent field of all ones |
| [`Encoding`](#encoding) | `rec` | a float encoding: the fields of its format and how it spends their patterns of an exponent field of all ones |
| [`Read`](#read) | `rec` | a pattern of an encoding as the ieee format whose fields mean what its fields mean |

| Functions | |
| :--- | :--- |
| [`float_literal`](#float_literal) | the floating point literal at `at`, its end at `consumed`: a sign, then a decimal, a hexadecimal float with its `p` exponent, `inf`, `infinity` or `nan`, none when there is none |
| [`float_bits`](#float_bits) | the pattern of `v` in format `f`, low bits first: a number rounded once from its text to the nearest of `f`, ties to even, into the subnormals and to infinity, and a nan with every fraction bit set |
| [`ieee_encoding`](#ieee_encoding) | the encoding of an ieee 754 format |
| [`extended`](#extended) | the format of one more exponent bit and the same bias as `e`'s, which holds every finite value of `e` at the same fields, its exponent field of all ones too |
| [`encoded_bits`](#encoded_bits) | the pattern of `v` in encoding `e`, low bits first, rounded once as `float_bits` rounds: an ieee encoding's as `float_bits` makes it, and another's rounded into its extended format, where every finite value it holds sits at its own fields, then past its largest finite value its nan or a refusal as its specials state |
| [`as_ieee`](#as_ieee) | the pattern `bits` of encoding `e` as the ieee format whose fields mean what its fields mean, so a printer of ieee formats writes it, and its text rounds back to it by `encoded_bits` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `IEEE` | `Specials` | `0` |  |
| `ONE_NAN` | `Specials` | `1` |  |
| `FINITE` | `Specials` | `2` |  |

## Types

### FloatForm

```mach
pub tag FloatForm: u8 {
    decimal;
    hex;
    infinity;
    nan;
}
```

what a floating point literal spells

| Case | Payload | |
| :--- | :--- | :--- |
| `decimal` |  | digits with an optional point and an optional `e` exponent |
| `hex` |  | a hexadecimal float, `0x` then hex digits with an optional point, then a `p` exponent |
| `infinity` |  | `inf` or `infinity`, in any case |
| `nan` |  | `nan`, in any case |

### Float

```mach
pub rec Float {
    text:     View;
    form:     FloatForm;
    negative: bool;
}
```

a floating point literal as read, its rounding left to the width the directive writes

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `View` | the literal, its sign included and a decimal's exponent letter with no digits left out |
| `form` | `FloatForm` | what it spells |
| `negative` | `bool` | whether it is signed `-` |

### Specials

```mach
pub def Specials: u8
```

how a float encoding spends the patterns ieee 754 gives its exponent field of all ones

| Field | Type | |
| :--- | :--- | :--- |
| `IEEE` |  | infinities and nans, as ieee 754's interchange formats, bfloat16 and ocp float8 e5m2 |
| `ONE_NAN` |  | finite values, but for the one nan of every exponent and fraction bit set, and no infinity, as ocp float8 e4m3: a value that rounds past the largest finite one, and an infinity, is that nan |
| `FINITE` |  | finite values only, as the ocp mx fp6 and fp4 formats: a value that rounds past the largest finite one is refused |

### Encoding

```mach
pub rec Encoding {
    format:   std.math.ieee.Format;
    specials: Specials;
}
```

a float encoding: the fields of its format and how it spends their patterns of an exponent field of all ones

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `std.math.ieee.Format` | the fields of its patterns |
| `specials` | `Specials` | what its patterns of an exponent field of all ones hold |

### Read

```mach
pub rec Read {
    format: std.math.ieee.Format;
    bits:   u128;
}
```

a pattern of an encoding as the ieee format whose fields mean what its fields mean

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `std.math.ieee.Format` | the format, the encoding's own for an ieee one, its extended format for another |
| `bits` | `u128` | the pattern in that format, a ONE_NAN encoding's nan the extended format's nan of the same fraction |

## Functions

### float_literal

```mach
pub fun float_literal(rd: *masc.core.syntax.Reader, at: usize, consumed: *usize) opt[Float]
```

the floating point literal at `at`, its end at `consumed`: a sign, then a decimal, a hexadecimal
float with its `p` exponent, `inf`, `infinity` or `nan`, none when there is none. a decimal's exponent letter and sign
with no digits after them are read and stand for no exponent, so `1e` is 1

### float_bits

```mach
pub fun float_bits(v: Float, f: std.math.ieee.Format) res[u128, std.text.parse.ParseError]
```

the pattern of `v` in format `f`, low bits first: a number rounded once from its text to the nearest of `f`, ties
to even, into the subnormals and to infinity, and a nan with every fraction bit set

### ieee_encoding

```mach
pub fun ieee_encoding(f: std.math.ieee.Format) Encoding
```

the encoding of an ieee 754 format

### extended

```mach
pub fun extended(e: Encoding) std.math.ieee.Format
```

the format of one more exponent bit and the same bias as `e`'s, which holds every finite value of `e` at the same
fields, its exponent field of all ones too

### encoded_bits

```mach
pub fun encoded_bits(v: Float, e: Encoding) res[u128, std.text.parse.ParseError]
```

the pattern of `v` in encoding `e`, low bits first, rounded once as `float_bits` rounds: an ieee encoding's as
`float_bits` makes it, and another's rounded into its extended format, where every finite value it holds sits at its
own fields, then past its largest finite value its nan or a refusal as its specials state

### as_ieee

```mach
pub fun as_ieee(e: Encoding, bits: u128) Read
```

the pattern `bits` of encoding `e` as the ieee format whose fields mean what its fields mean, so a printer of ieee
formats writes it, and its text rounds back to it by `encoded_bits`

