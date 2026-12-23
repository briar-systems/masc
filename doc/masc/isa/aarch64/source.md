[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **source**

# masc.isa.aarch64.source

the aarch64 set's assembly source dialect

its comments run from `//`, `;` ends a statement, `.align` takes a power of two, and its data directives are
`.hword` two bytes, `.word` four and `.xword` and `.dword` eight, with the other widths below. its directives:
`.arch` restates the selection by an architecture and its modifiers, a level of the catalog of that kind,
`.arch_extension` adds an extension, or after `no` removes it with every extension
that implies it, and `.inst` states instructions by their encodings, one after each comma, each a word of the four
bytes every A64 instruction has. nothing states what such an encoding does, so its effect is the opaque one, which
may read and write every register and memory and jump anywhere or fall through, and surely touches no register.
`.tlsdesccall` marks the blr after it with R_AARCH64_TLSDESC_CALL naming its symbol (aaelf64, "Thread-local storage
descriptors"). `.streaming` and `.nonstreaming` state whether the code after them runs in streaming sve mode, for code
entered in it, as `smstart sm` and `smstop sm` enter and leave it for the code after them. its mapping symbols are
mink's, per format (`mink.format.pair.Mapping`).

Source: [`src/isa/aarch64/source.mach`](../../../../src/isa/aarch64/source.mach)

Uses types from [`masc.core.effect`](../../core/effect.md), [`masc.core.source`](../../core/source.md), [`masc.core.state`](../../core/state.md).

| Functions | |
| :--- | :--- |
| [`parcel`](#parcel) | the code at `at`, four bytes at a time, the bytes left when fewer |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPAQUE` | `masc.core.effect.Effect` | `effect.Effect{...}` | what an encoding no row states does: anything, its registers opaque, since no operand value decides them |
| `SOURCE` | `masc.core.source.Source` | `source.Source{...}` | the dialect of aarch64's assemblers |

## Functions

### parcel

```mach
pub fun parcel(ctx: *masc.core.state.Context, data: *u8, len: usize, at: usize) usize
```

the code at `at`, four bytes at a time, the bytes left when fewer

