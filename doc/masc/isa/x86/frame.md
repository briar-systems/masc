[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **frame**

# masc.isa.x86.frame

the call frame state x86 functions start in, which the set's architecture rows state

a call pushes the return address, so a function starts with the canonical
frame address one slot above the stack pointer and the return address
saved just below it (x86-64 psabi, "DWARF Definition", and the i386 psabi):
rsp+8 with the return address at cfa-8 in 64-bit code, esp+4 at cfa-4 in
32-bit code. code offsets are in bytes and data offsets in stack slots in
its cie. the return address column is mink's.

Source: [`src/isa/x86/frame.mach`](../../../../src/isa/x86/frame.mach)

Uses types from [`masc.core.register`](../../core/register.md), [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RSP` | `masc.core.register.Id` | `0x1_0004` | rsp and esp, each register.make of its class and number: rsp is number 4 of class 0, esp number 4 of class 1 |
| `ESP` | `masc.core.register.Id` | `0x2_0004` |  |
| `X86_64` | `masc.core.set.Frame` | `S.Frame{...}` | the frame state of 64-bit code |
| `I386` | `masc.core.set.Frame` | `S.Frame{...}` | the frame state of 32-bit code |

