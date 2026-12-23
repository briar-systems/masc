[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **set**

# masc.isa.x86.set

the x86 set's registration record

one record for i386 and x86_64: each architecture enters its code width, which `.code16`, `.code32` and `.code64`
switch, and the catalog's rows admit a width by their requirements. the record only names the pieces, each the owner
of its own tables. a jump's 8-bit target relaxes to its instruction's wider one at the code width (gen_relax), a
conditional jump's inverse is the row of its negated condition (gen_invert), and x86 code is not compressed here

Source: [`src/isa/x86/set.mach`](../../../../src/isa/x86/set.mach)

Uses types from [`masc.core.set`](../../core/set.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `masc.core.set.Set` | `set.Set{...}` | the registration of x86 at its widths |

