[masc](../README.md) / [walk](README.md) / **numbers**

# masc.walk.numbers

the numbers the walk knows registers hold

Source: [`src/walk/numbers.mach`](../../../src/walk/numbers.mach)

Uses types from [`masc.codec`](../codec.md).

| Functions | |
| :--- | :--- |
| [`narrowed`](#narrowed) | frame `f` as row `row` holds it: a number in a register narrower than 64 bits sign-extended from its width, as only its low bits are the register's, which every number the walk forms holds exactly |
| [`number_in`](#number_in) | the number the register operand `op` of `ins` holds under `p`, sign-extended from its width, none where the walk knows none |

---

## Functions

### narrowed

```mach
pub fun narrowed(w: *Walk, row: u32, f: Frame) Frame
```

frame `f` as row `row` holds it: a number in a register narrower than 64 bits sign-extended from its width, as only
its low bits are the register's, which every number the walk forms holds exactly

### number_in

```mach
pub fun number_in(w: *Walk, p: *Point, ins: *masc.codec.Decoded, op: u8) opt[Number]
```

the number the register operand `op` of `ins` holds under `p`, sign-extended from its width, none where the walk
knows none

