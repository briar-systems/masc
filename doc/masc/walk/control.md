[masc](../README.md) / [walk](README.md) / **control**

# masc.walk.control

the operands whose secrecy decides an instruction's time or where control goes

Source: [`src/walk/control.mach`](../../../src/walk/control.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.ct`](../core/ct.md), [`masc.core.effect`](../core/effect.md), [`masc.core.footprint`](../core/footprint.md).

| Functions | |
| :--- | :--- |
| [`latency`](#latency) | the latency refusal of a secret in an input of `ins`, none when its timing depends on no input holding one under the walk's timing context, as `ct.latency` decides for each: an operand it reads, the data of a memory operand it reads, the data of an access no operand names, and a register no operand names that it reads, but one it accrues flags into |
| [`first_secret`](#first_secret) | the first operand of `ins` whose registers hold a secret, field.NO_OPERAND when none does |
| [`control`](#control) | the control refusal of `ins`: a transfer that may fall through decided by a secret, or one to a target formed from one |

---

## Functions

### latency

```mach
pub fun latency(w: *Walk, p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, secret: u32) opt[masc.core.ct.Refusal]
```

the latency refusal of a secret in an input of `ins`, none when its timing depends on no input holding one under the
walk's timing context, as `ct.latency` decides for each: an operand it reads, the data of a memory operand it reads, the
data of an access no operand names, and a register no operand names that it reads, but one it accrues flags into

### first_secret

```mach
pub fun first_secret(secret: u32, count: u32) u8
```

the first operand of `ins` whose registers hold a secret, field.NO_OPERAND when none does

### control

```mach
pub fun control(w: *Walk, p: *Point, ins: *masc.codec.Decoded, c: *masc.core.effect.Control, held: bool, stacked: bool, secret: u32) opt[masc.core.ct.Refusal]
```

the control refusal of `ins`: a transfer that may fall through decided by a secret, or one to a target formed from
one. `held` is whether what it reads but the values it pops is secret, and `stacked` whether a value it pops is.
the values a transfer pops decide it only through the condition and the chooser its effect names, but for a
conditional or indirect one that names neither, which every value it reads may decide

