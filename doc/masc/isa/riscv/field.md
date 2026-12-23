[masc](../../README.md) / [isa](../README.md) / [riscv](README.md) / **field**

# masc.isa.riscv.field

the riscv field kinds, and the operand layouts rows are built from

almost every riscv field is a slice of an operand's number: the split b, j,
s and compressed immediates are pieces of one encoded number, with the
implied zero low bit stated as the immediate's scale, and the register-prime
fields are a register range of x8 to x15 in three bits. those go through the
core's unit kind. a layout states the pieces and the operand shape once. the
operand's index and part are the row's, so a piece becomes a slice in
`layout.slices` when a row is written, and the generator emits those slices as
static rows.

a kind exists only where slices cannot express the encoding:
  sregs       a unit that codes the two s-register operands of zcmp's
              cm.mva01s and cm.mvsa01 in three bits each, encoding them
              whole rather than through slices
  stack       zcmp's stack adjustment, whose two bits depend on the
              register list and the width
  raw         an `.insn` raw encoding longer than 64 bits, a literal number
              written whole and padded with zero bytes to the field's width

the layouts, choices, positions and the values they exclude are the
generator's, read from the fields topic of its riscv overlay
(gen/data/riscv/fields.txt) with the citation of each, and written as
gen_field, which a consumer names. the kinds and the field table are
written here, and the topic states each kind's index in the table.

the shift amount is five bits at rv32 and for the w forms, and six bits for
the rv64 forms. width is the xlen state, so the two forms are two rows that
require xlen=32 or xlen=64 and use `SHAMTW` or `SHAMTD`, which is how
riscv-opcodes states them too. no kind reads the width. the vector mask `vm`
is the enumerant `VM`, whose unmasked spelling is empty because the bit is
one when no mask is written. csr numbers are a twelve bit layout a row names
as an id of the csr space.

Source: [`src/isa/riscv/field.mach`](../../../../src/isa/riscv/field.mach)

Uses types from [`masc.core.field`](../../core/field.md), [`masc.core.form`](../../core/form.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SREGS` | `masc.core.field.Kind` | `field.Kind{...}` | a unit that codes two s registers in three bits each, at the bits of SREG7 and SREG2, with no slices |
| `STACK` | `masc.core.field.Kind` | `field.Kind{...}` | zcmp's stack adjustment: the register list's base plus sixteen times two bits |
| `RAW` | `masc.core.field.Kind` | `field.Kind{...}` | a raw encoding of a literal number, its bytes in order and zero padded to the field's width |
| `TABLE` | `masc.core.field.Table` | `field.Table{...}` | the riscv field table, its units little-endian |
| `FORMS` | `masc.core.form.FormFields` | `core_form.FormFields{...}` |  |

