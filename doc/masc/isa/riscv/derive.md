[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **derive**

# masc.isa.riscv.derive

the risc-v aliases whose base values are computed from the alias's, which no source states

the vector spec encodes no vmslt.vi or vmsltu.vi, and notes that each is
vmsle{u}.vi with the immediate less one (src/unpriv/vector-common.adoc,
"Vector Integer Compare Instructions"), and vmsltu.vi with 0, which no
unsigned value is below, is vmsne.vv of a register with itself. each is
read only: the printer writes the base. an immediate whose decrement leaves the base's simm5 is
refused by the base, so the alias reads -15 to 16. the dialect topic names
each derivation an alias row takes (gen/data/riscv/dialect.txt, `derive`).

Source: [`src/isa/riscv/derive.mach`](../../../../src/isa/riscv/derive.mach)

Uses types from [`masc.core.syntax`](../../core/syntax.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LESS_ONE` | `masc.core.syntax.Derive` | `syntax.Derive{...}` | vmslt.vi over vmsle.vi |
| `LESS_ONE_UNSIGNED` | `masc.core.syntax.Derive` | `syntax.Derive{...}` | vmsltu.vi over vmsleu.vi, but for 0 |
| `NONE_BELOW` | `masc.core.syntax.Derive` | `syntax.Derive{...}` | vmsltu.vi with 0 over vmsne.vv |

