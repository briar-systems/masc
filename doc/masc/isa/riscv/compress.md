[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **compress**

# masc.isa.riscv.compress

the risc-v compression policy: a base instruction is written in its compressed form when the selection admits one

so `addi a0, a0, 1` is written `c.addi a0, 1` when the compressed
extensions are on. the shapes are generated from the reviewed compressions of the dialect
(gen_compress) and the generic walk is the core's, so the policy is the
table and the selection: with no C or Zca no compressed row is admitted and
the base instruction is written as it is. a symbolic operand is compressed
only as the target of a branch or jump whose compressed row the
relaxations grow back, as `beq a0, zero, label`, which the layout grows
when the label is out of reach.

Source: [`src/isa/riscv/compress.mach`](../../../../src/isa/riscv/compress.mach)

Uses types from [`masc.core.compress`](../../core/compress.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COMPRESSIONS` | `masc.core.compress.Compressions` | `compress.Compressions{...}` | the compressions, generated from the reviewed compressions of the dialect |

