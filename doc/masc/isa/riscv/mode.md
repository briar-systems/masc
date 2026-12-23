[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **mode**

# masc.isa.riscv.mode

the risc-v assembler modes

pic: whether the source is position independent code, which decides what
`la` loads (riscv-asm-manual, "Pseudoinstructions" and ".option"). nopic
is the start.

relax: whether the linker may relax the code, so a relocation of a kind the
psabi lets the linker relax carries R_RISCV_RELAX beside it, and that
instruction is one the linker may resize (psabi, "Linker Relaxation").
relax is the start, as it is mirl's.

Source: [`src/isa/riscv/mode.mach`](../../../../src/isa/riscv/mode.mach)

Uses types from [`masc.core.mode`](../../core/mode.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOPIC` | `masc.core.mode.Value` | `mode.Value{...}` |  |
| `PIC` | `masc.core.mode.Value` | `mode.Value{...}` |  |
| `NORELAX` | `masc.core.mode.Value` | `mode.Value{...}` |  |
| `RELAX` | `masc.core.mode.Value` | `mode.Value{...}` |  |
| `POSITION` | `masc.core.mode.Mode` | `mode.Mode{...}` |  |
| `RELAXING` | `masc.core.mode.Mode` | `mode.Mode{...}` |  |
| `MODES` | `masc.core.mode.Modes` | `mode.Modes{...}` |  |
| `RELAXED` | `masc.core.mode.Settings` | `mode.Settings{...}` | what holds while the source is relaxed |

