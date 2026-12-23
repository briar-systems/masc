[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **frame**

# masc.isa.aarch64.frame

the call frame state aarch64 functions start in, which the set's architecture row states

a call leaves the return address in x30, so a function starts with the
canonical frame address at sp and nothing saved (aapcs64, "DWARF Register
Names"). code offsets are in bytes and data offsets in 4 byte units in
its cie. the return address column is mink's.

Source: [`src/isa/aarch64/frame.mach`](../../../../src/isa/aarch64/frame.mach)

Uses types from [`masc.core.register`](../../core/register.md), [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SP` | `masc.core.register.Id` | `0x5_001F` | sp, register.make of its class and number: number 31 of class 4 |
| `FRAME` | `masc.core.set.Frame` | `S.Frame{...}` | the frame state of aarch64 code |

