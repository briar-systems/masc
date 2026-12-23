[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **leb**

# masc.isa.wasm.leb

wasm's LEB128 integers, as its binary format reads them

an integer of N bits is at most ceil(N / 7) bytes, every byte but the last with its high bit set, and the bits of
its last byte past N are zero for an unsigned one and the sign's copies for a signed one (WebAssembly Specification
release 3.0, tag wg-3.0, 5.1-binary.values.spectec, BuN and BsN). a longer form, or one whose unused bits break
that, is overlong and refused. a form of fewer bytes than the bound with redundant bytes inside it is admitted, and
read as its value. masc writes a resolved value in its shortest form and a relocation's site padded to the bound, as
the relocation rows patch it, so a read of a padded number that names no relocation and a write of its value may
differ in length, which no row keeps.

Source: [`src/isa/wasm/leb.mach`](../../../../src/isa/wasm/leb.mach)

Uses types from [`masc.core.field`](../../core/field.md).

| Type | | |
| :--- | :--- | :--- |
| [`Read`](#read) | `rec` | a value read and how many bytes it took |

| Functions | |
| :--- | :--- |
| [`unsigned`](#unsigned) | the unsigned integer of `bits` at `at` of the `len` bytes at `data`, refused for operand `op` |
| [`signed`](#signed) | the signed integer of `bits` at `at`, its value's bits as a u64, refused for operand `op` |
| [`put_unsigned`](#put_unsigned) | `v` written as the shortest unsigned LEB128 |
| [`put_signed`](#put_signed) | `v` written as the shortest signed LEB128 |
| [`put_site`](#put_site) | the zero a relocation's site holds before the link writes its value, padded to `bytes` bytes: every byte but the last with its high bit set, read as 0 whether the site is signed or unsigned |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OVERLONG` | `str` | `"LEB128 longer than its integer's bytes or with bits past its width"` |  |

## Types

### Read

```mach
pub rec Read {
    value: u64;
    len:   usize;
}
```

a value read and how many bytes it took

## Functions

### unsigned

```mach
pub fun unsigned(data: *u8, len: usize, at: usize, bits: u32, op: u8) res[Read, masc.core.field.Refusal]
```

the unsigned integer of `bits` at `at` of the `len` bytes at `data`, refused for operand `op`

### signed

```mach
pub fun signed(data: *u8, len: usize, at: usize, bits: u32, op: u8) res[Read, masc.core.field.Refusal]
```

the signed integer of `bits` at `at`, its value's bits as a u64, refused for operand `op`

### put_unsigned

```mach
pub fun put_unsigned(out: *std.collections.vector.Vector[u8], v: u64)
```

`v` written as the shortest unsigned LEB128

### put_signed

```mach
pub fun put_signed(out: *std.collections.vector.Vector[u8], v: i64)
```

`v` written as the shortest signed LEB128

### put_site

```mach
pub fun put_site(out: *std.collections.vector.Vector[u8], bytes: usize)
```

the zero a relocation's site holds before the link writes its value, padded to `bytes` bytes: every byte but the last
with its high bit set, read as 0 whether the site is signed or unsigned

