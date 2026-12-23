[masc](../../README.md) / [isa](../README.md) / [x86](README.md) / **form**

# masc.isa.x86.form

the x86 encoding form: the choices among the encodings of one instruction that its values leave open

a choice is bits of the instruction's form (masc.core.form), which decode
writes where the bytes read are not the ones the zero form would write and
encode reads, so every encoding a row decodes encodes back to its bytes.
the zero form is the preference.

the choices spelled as pseudo-prefixes have their markers: {disp8} and
{disp32}, the displacement's width where a shorter one would do, and on a
branch {disp32} its row of a wider target, as `{disp32} jmp l` is e9 (a
loop of no wider row is refused under it), {rex} and {rex2}, a prefix no
register needs, {load} and {store},
the direction of a register-to-register form that has both, {vex3},
{evex} and {vex}, the vex prefix's long form and the encoding space, and
{addr}, an address-size override on an address no register states the size
of, an absolute address, a rip-relative one or an a0 to a3 move's, which is
then the other size the code width reaches, as `{addr} mov eax, dword ptr
[0x10]` is 67 8b 04 25 in 64-bit code (Intel SDM 325462-093US Vol 1 3.6.1).
the rest have no marker:
  sib            a SIB byte the address does not need
  payload bits   the bits of a rex, rex2, vex or evex prefix that no operand decides, in the rex2 payload's order:
                 b3, x3, r3, w, b4, x4 and r4, one form bit each from bit 8. a rex prefix holds the first four, and a
                 vex or evex prefix holds any of them but b4, x4 and r4 free, as w of a row that ignores it
  length         the vector length a vex or evex prefix holds where its row ignores it, as of a scalar operation
                 or beside sae, two bits from bit 29
  prefix slots   the legacy prefixes as read, three slots of four bits from bit 15, each 0 for none or the
                 position of its byte in PREFIXES plus one, written in place of the canonical run when it is not
                 the one the instruction's values give, as a repeated, ignored or reordered prefix. a longer run
                 is refused when it is not the canonical one

Source: [`src/isa/x86/form.mach`](../../../../src/isa/x86/form.mach)

Uses types from [`masc.core.form`](../../core/form.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DISP` | `u32` | `0x3` |  |
| `DISP8` | `u32` | `0x1` |  |
| `DISP32` | `u32` | `0x2` |  |
| `REX` | `u32` | `0x4` |  |
| `REX2` | `u32` | `0x8` |  |
| `DIRECTION` | `u32` | `0x30` |  |
| `LOAD` | `u32` | `0x10` |  |
| `STORE` | `u32` | `0x20` |  |
| `ENCODING` | `u32` | `0xC0` |  |
| `VEX3` | `u32` | `0x40` |  |
| `EVEX` | `u32` | `0x80` |  |
| `VEX` | `u32` | `0xC0` |  |
| `SIB` | `u32` | `0x0800_0000` |  |
| `ADDRESS` | `u32` | `0x1000_0000` |  |
| `LENGTH` | `u32` | `0x6000_0000` |  |
| `LENGTH_SHIFT` | `u32` | `29` |  |
| `PAYLOAD` | `u32` | `0x7F00` | the payload bits as form bits, and the shift from payload bit to form bit |
| `PAYLOAD_SHIFT` | `u32` | `8` |  |
| `SLOTS` | `u32` | `0x07FF_8000` | the prefix slots, each SLOT_BITS wide from bit SLOTS_SHIFT |
| `SLOTS_SHIFT` | `u32` | `15` |  |
| `SLOT_BITS` | `u32` | `4` |  |
| `SLOT_COUNT` | `u32` | `3` |  |
| `PREFIXES` | `[11]u8` | `[11]u8{...}` | the legacy prefixes a slot names by position plus one |
| `PREFIX_COUNT` | `u32` | `11` |  |
| `FIELDS` | `masc.core.form.FormFields` | `form.FormFields{...}` |  |

