[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **alias**

# masc.isa.aarch64.alias

the aarch64 aliases whose base values are computed from the alias's, or whose preference is a function of the base's

the instruction model states each alias's assembly, the condition under which it is an alias and the one under which
it is the preferred disassembly, and for these the page states the base's operands as expressions of the alias's,
as bfi's `BFM <Wd>, <Wn>, #(-<lsb> MOD 32), #(<width>-1)`, which no source spells. the aliases topic
(gen/data/aarch64/aliases.txt) names the derivation each of them takes, a pair of functions here:
  \<name>_base:  the base's values from the alias's, false where they have no base form, as a bitfield past the
                register's width, or where another spelling reads them, as a mov that movz encodes is no movn's
  \<name>_alias: the alias's values from the base's, false where the model does not prefer the alias
every value a source gives is already in place, so each function fills only the values the generated sources mark
derived. the preferences follow the pages' pseudocode: BFXPreferred, MoveWidePreferred and SVEMoveMaskPreferred of
the shared pseudocode library, as AARCHMRS_OPENSOURCE_A_profile_FAT-2026-09 states them.

Source: [`src/isa/aarch64/alias.mach`](../../../../src/isa/aarch64/alias.mach)

Uses types from [`masc.core.operand`](../../core/operand.md).

| Functions | |
| :--- | :--- |
| [`bfc_32_base`](#bfc_32_base) | the bfm immr and imms of bfc on w registers from its lsb and width, false past 32 bits |
| [`bfc_32_alias`](#bfc_32_alias) | bfc's lsb and width from a 32-bit bfm's immr and imms, false where imms is not below immr |
| [`bfc_64_base`](#bfc_64_base) | the bfm immr and imms of bfc on x registers from its lsb and width, false past 64 bits |
| [`bfc_64_alias`](#bfc_64_alias) | bfc's lsb and width from a 64-bit bfm's immr and imms, false where imms is not below immr |
| [`bfi_32_base`](#bfi_32_base) | the bfm immr and imms of bfi on w registers from its lsb and width, false past 32 bits |
| [`bfi_32_alias`](#bfi_32_alias) | bfi's lsb and width from a 32-bit bfm's immr and imms, false where imms is not below immr |
| [`bfi_64_base`](#bfi_64_base) | the bfm immr and imms of bfi on x registers from its lsb and width, false past 64 bits |
| [`bfi_64_alias`](#bfi_64_alias) | bfi's lsb and width from a 64-bit bfm's immr and imms, false where imms is not below immr |
| [`sbfiz_32_base`](#sbfiz_32_base) | the sbfm immr and imms of sbfiz on w registers from its lsb and width, false past 32 bits |
| [`sbfiz_32_alias`](#sbfiz_32_alias) | sbfiz's lsb and width from a 32-bit sbfm's immr and imms, false where imms is not below immr |
| [`sbfiz_64_base`](#sbfiz_64_base) | the sbfm immr and imms of sbfiz on x registers from its lsb and width, false past 64 bits |
| [`sbfiz_64_alias`](#sbfiz_64_alias) | sbfiz's lsb and width from a 64-bit sbfm's immr and imms, false where imms is not below immr |
| [`ubfiz_32_base`](#ubfiz_32_base) | the ubfm immr and imms of ubfiz on w registers from its lsb and width, false past 32 bits |
| [`ubfiz_32_alias`](#ubfiz_32_alias) | ubfiz's lsb and width from a 32-bit ubfm's immr and imms, false where imms is not below immr |
| [`ubfiz_64_base`](#ubfiz_64_base) | the ubfm immr and imms of ubfiz on x registers from its lsb and width, false past 64 bits |
| [`ubfiz_64_alias`](#ubfiz_64_alias) | ubfiz's lsb and width from a 64-bit ubfm's immr and imms, false where imms is not below immr |
| [`bfxil_32_base`](#bfxil_32_base) | the bfm imms of bfxil on w registers from its lsb and width, false past 32 bits |
| [`bfxil_32_alias`](#bfxil_32_alias) | bfxil's width from a 32-bit bfm's immr and imms, false where imms is below immr |
| [`bfxil_64_base`](#bfxil_64_base) | the bfm imms of bfxil on x registers from its lsb and width, false past 64 bits |
| [`bfxil_64_alias`](#bfxil_64_alias) | bfxil's width from a 64-bit bfm's immr and imms, false where imms is below immr |
| [`sbfx_32_base`](#sbfx_32_base) | the sbfm imms of sbfx on w registers from its lsb and width, false past 32 bits |
| [`sbfx_32_alias`](#sbfx_32_alias) | sbfx's width from a 32-bit sbfm's immr and imms, false where BFXPreferred does not hold |
| [`sbfx_64_base`](#sbfx_64_base) | the sbfm imms of sbfx on x registers from its lsb and width, false past 64 bits |
| [`sbfx_64_alias`](#sbfx_64_alias) | sbfx's width from a 64-bit sbfm's immr and imms, false where BFXPreferred does not hold |
| [`ubfx_32_base`](#ubfx_32_base) | the ubfm imms of ubfx on w registers from its lsb and width, false past 32 bits |
| [`ubfx_32_alias`](#ubfx_32_alias) | ubfx's width from a 32-bit ubfm's immr and imms, false where BFXPreferred does not hold |
| [`ubfx_64_base`](#ubfx_64_base) | the ubfm imms of ubfx on x registers from its lsb and width, false past 64 bits |
| [`ubfx_64_alias`](#ubfx_64_alias) | ubfx's width from a 64-bit ubfm's immr and imms, false where BFXPreferred does not hold |
| [`lsl_32_base`](#lsl_32_base) | the ubfm immr and imms of lsl on w registers from its shift, false for a shift past 31 |
| [`lsl_32_alias`](#lsl_32_alias) | lsl's shift from a 32-bit ubfm's immr and imms, false where imms + 1 is not immr |
| [`lsl_64_base`](#lsl_64_base) | the ubfm immr and imms of lsl on x registers from its shift, false for a shift past 63 |
| [`lsl_64_alias`](#lsl_64_alias) | lsl's shift from a 64-bit ubfm's immr and imms, false where imms + 1 is not immr |
| [`sign_extend_base`](#sign_extend_base) | sxtb, sxth and sxtw of a 64-bit sbfm: the source register is the x register of the alias's w one |
| [`sign_extend_alias`](#sign_extend_alias) | the w source register of sxtb, sxth or sxtw from a 64-bit sbfm's x one, false for a value that is no register |
| [`cb_plus_one_base`](#cb_plus_one_base) | the base's immediate at operand 1, one less than the alias's, false where the alias holds none |
| [`cb_plus_one_alias`](#cb_plus_one_alias) | the alias's immediate at operand 1 from the base's, one more, false where the base holds none |
| [`cb_minus_one_base`](#cb_minus_one_base) | the base's immediate at operand 1, one more than the alias's, false where the alias holds none |
| [`cb_minus_one_alias`](#cb_minus_one_alias) | the alias's immediate at operand 1 from the base's, one less, false where the base holds none |
| [`cflt_plus_one_base`](#cflt_plus_one_base) | the base's immediate at operand 2, one less than the alias's, false where the alias holds none |
| [`cflt_plus_one_alias`](#cflt_plus_one_alias) | the alias's immediate at operand 2 from the base's, one more, false where the base holds none |
| [`cflt_minus_one_base`](#cflt_minus_one_base) | the base's immediate at operand 2, one more than the alias's, false where the alias holds none |
| [`cflt_minus_one_alias`](#cflt_minus_one_alias) | the alias's immediate at operand 2 from the base's, one less, false where the base holds none |
| [`movz_32_base`](#movz_32_base) | movz's imm16 and hw of mov on w registers, false where no movz writes the value |
| [`movz_32_alias`](#movz_32_alias) | the value mov writes of a 32-bit movz, false where imm16 is zero and shifted |
| [`movz_64_base`](#movz_64_base) | movz's imm16 and hw of mov on x registers, false where no movz writes the value |
| [`movz_64_alias`](#movz_64_alias) | the value mov writes of a 64-bit movz, false where imm16 is zero and shifted |
| [`movn_32_base`](#movn_32_base) | movn's imm16 and hw of mov on w registers, false where movz writes the value or no movn does |
| [`movn_32_alias`](#movn_32_alias) | the value mov writes of a 32-bit movn, false where imm16 is zero and shifted or all ones |
| [`movn_64_base`](#movn_64_base) | movn's imm16 and hw of mov on x registers, false where movz writes the value or no movn does |
| [`movn_64_alias`](#movn_64_alias) | the value mov writes of a 64-bit movn, false where imm16 is zero and shifted |
| [`orr_mov_32_base`](#orr_mov_32_base) | whether mov of a 32-bit immediate is orr's, true where no movz or movn writes it |
| [`orr_mov_32_alias`](#orr_mov_32_alias) | whether a 32-bit orr's immediate is preferred as mov, true where no movz or movn writes it |
| [`orr_mov_64_base`](#orr_mov_64_base) | whether mov of a 64-bit immediate is orr's, true where no movz or movn writes it |
| [`orr_mov_64_alias`](#orr_mov_64_alias) | whether a 64-bit orr's immediate is preferred as mov, true where no movz or movn writes it |
| [`invert_8_base`](#invert_8_base) | the base's immediate at operand 1, the alias's with its 8 bits inverted, false where the alias holds none |
| [`invert_8_alias`](#invert_8_alias) | the alias's immediate at operand 1, the base's with its 8 bits inverted, false where the base holds none |
| [`invert_16_base`](#invert_16_base) | the base's immediate at operand 1, the alias's with its 16 bits inverted, false where the alias holds none |
| [`invert_16_alias`](#invert_16_alias) | the alias's immediate at operand 1, the base's with its 16 bits inverted, false where the base holds none |
| [`invert_32_base`](#invert_32_base) | the base's immediate at operand 1, the alias's with its 32 bits inverted, false where the alias holds none |
| [`invert_32_alias`](#invert_32_alias) | the alias's immediate at operand 1, the base's with its 32 bits inverted, false where the base holds none |
| [`invert_64_base`](#invert_64_base) | the base's immediate at operand 1, the alias's with its 64 bits inverted, false where the alias holds none |
| [`invert_64_alias`](#invert_64_alias) | the alias's immediate at operand 1, the base's with its 64 bits inverted, false where the base holds none |
| [`dupm_mov_16_base`](#dupm_mov_16_base) | whether mov of 16-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate |
| [`dupm_mov_16_alias`](#dupm_mov_16_alias) | whether dupm of 16-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate |
| [`dupm_mov_32_base`](#dupm_mov_32_base) | whether mov of 32-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate |
| [`dupm_mov_32_alias`](#dupm_mov_32_alias) | whether dupm of 32-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate |
| [`dupm_mov_64_base`](#dupm_mov_64_base) | whether mov of 64-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate |
| [`dupm_mov_64_alias`](#dupm_mov_64_alias) | whether dupm of 64-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate |
| [`dup_scalar_b_base`](#dup_scalar_b_base) | dup's z register and index 0 of mov from the b register, false for a value that is no register |
| [`dup_scalar_b_alias`](#dup_scalar_b_alias) | the b register mov names of dup's element 0, false where the index is not 0 |
| [`dup_scalar_h_base`](#dup_scalar_h_base) | dup's z register and index 0 of mov from the h register, false for a value that is no register |
| [`dup_scalar_h_alias`](#dup_scalar_h_alias) | the h register mov names of dup's element 0, false where the index is not 0 |
| [`dup_scalar_s_base`](#dup_scalar_s_base) | dup's z register and index 0 of mov from the s register, false for a value that is no register |
| [`dup_scalar_s_alias`](#dup_scalar_s_alias) | the s register mov names of dup's element 0, false where the index is not 0 |
| [`dup_scalar_d_base`](#dup_scalar_d_base) | dup's z register and index 0 of mov from the d register, false for a value that is no register |
| [`dup_scalar_d_alias`](#dup_scalar_d_alias) | the d register mov names of dup's element 0, false where the index is not 0 |
| [`dup_scalar_q_base`](#dup_scalar_q_base) | dup's z register and index 0 of mov from the q register, false for a value that is no register |
| [`dup_scalar_q_alias`](#dup_scalar_q_alias) | the q register mov names of dup's element 0, false where the index is not 0 |
| [`dup_indexed_base`](#dup_indexed_base) | dup's mov of an element past 0, which the scalar spelling writes otherwise |
| [`dup_indexed_alias`](#dup_indexed_alias) | whether dup is preferred as mov of an indexed element, true where its index is past 0 |
| [`lengthen_base`](#lengthen_base) | sxtl and uxtl: the shift is 0 |
| [`lengthen_alias`](#lengthen_alias) | whether sshll or ushll is preferred as sxtl or uxtl, true where its shift is 0 |

---

## Functions

### bfc_32_base

```mach
pub fun bfc_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm immr and imms of bfc on w registers from its lsb and width, false past 32 bits

### bfc_32_alias

```mach
pub fun bfc_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfc's lsb and width from a 32-bit bfm's immr and imms, false where imms is not below immr

### bfc_64_base

```mach
pub fun bfc_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm immr and imms of bfc on x registers from its lsb and width, false past 64 bits

### bfc_64_alias

```mach
pub fun bfc_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfc's lsb and width from a 64-bit bfm's immr and imms, false where imms is not below immr

### bfi_32_base

```mach
pub fun bfi_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm immr and imms of bfi on w registers from its lsb and width, false past 32 bits

### bfi_32_alias

```mach
pub fun bfi_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfi's lsb and width from a 32-bit bfm's immr and imms, false where imms is not below immr

### bfi_64_base

```mach
pub fun bfi_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm immr and imms of bfi on x registers from its lsb and width, false past 64 bits

### bfi_64_alias

```mach
pub fun bfi_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfi's lsb and width from a 64-bit bfm's immr and imms, false where imms is not below immr

### sbfiz_32_base

```mach
pub fun sbfiz_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the sbfm immr and imms of sbfiz on w registers from its lsb and width, false past 32 bits

### sbfiz_32_alias

```mach
pub fun sbfiz_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

sbfiz's lsb and width from a 32-bit sbfm's immr and imms, false where imms is not below immr

### sbfiz_64_base

```mach
pub fun sbfiz_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the sbfm immr and imms of sbfiz on x registers from its lsb and width, false past 64 bits

### sbfiz_64_alias

```mach
pub fun sbfiz_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

sbfiz's lsb and width from a 64-bit sbfm's immr and imms, false where imms is not below immr

### ubfiz_32_base

```mach
pub fun ubfiz_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm immr and imms of ubfiz on w registers from its lsb and width, false past 32 bits

### ubfiz_32_alias

```mach
pub fun ubfiz_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

ubfiz's lsb and width from a 32-bit ubfm's immr and imms, false where imms is not below immr

### ubfiz_64_base

```mach
pub fun ubfiz_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm immr and imms of ubfiz on x registers from its lsb and width, false past 64 bits

### ubfiz_64_alias

```mach
pub fun ubfiz_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

ubfiz's lsb and width from a 64-bit ubfm's immr and imms, false where imms is not below immr

### bfxil_32_base

```mach
pub fun bfxil_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm imms of bfxil on w registers from its lsb and width, false past 32 bits

### bfxil_32_alias

```mach
pub fun bfxil_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfxil's width from a 32-bit bfm's immr and imms, false where imms is below immr

### bfxil_64_base

```mach
pub fun bfxil_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the bfm imms of bfxil on x registers from its lsb and width, false past 64 bits

### bfxil_64_alias

```mach
pub fun bfxil_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

bfxil's width from a 64-bit bfm's immr and imms, false where imms is below immr

### sbfx_32_base

```mach
pub fun sbfx_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the sbfm imms of sbfx on w registers from its lsb and width, false past 32 bits

### sbfx_32_alias

```mach
pub fun sbfx_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

sbfx's width from a 32-bit sbfm's immr and imms, false where BFXPreferred does not hold

### sbfx_64_base

```mach
pub fun sbfx_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the sbfm imms of sbfx on x registers from its lsb and width, false past 64 bits

### sbfx_64_alias

```mach
pub fun sbfx_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

sbfx's width from a 64-bit sbfm's immr and imms, false where BFXPreferred does not hold

### ubfx_32_base

```mach
pub fun ubfx_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm imms of ubfx on w registers from its lsb and width, false past 32 bits

### ubfx_32_alias

```mach
pub fun ubfx_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

ubfx's width from a 32-bit ubfm's immr and imms, false where BFXPreferred does not hold

### ubfx_64_base

```mach
pub fun ubfx_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm imms of ubfx on x registers from its lsb and width, false past 64 bits

### ubfx_64_alias

```mach
pub fun ubfx_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

ubfx's width from a 64-bit ubfm's immr and imms, false where BFXPreferred does not hold

### lsl_32_base

```mach
pub fun lsl_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm immr and imms of lsl on w registers from its shift, false for a shift past 31

### lsl_32_alias

```mach
pub fun lsl_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

lsl's shift from a 32-bit ubfm's immr and imms, false where imms + 1 is not immr

### lsl_64_base

```mach
pub fun lsl_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the ubfm immr and imms of lsl on x registers from its shift, false for a shift past 63

### lsl_64_alias

```mach
pub fun lsl_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

lsl's shift from a 64-bit ubfm's immr and imms, false where imms + 1 is not immr

### sign_extend_base

```mach
pub fun sign_extend_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

sxtb, sxth and sxtw of a 64-bit sbfm: the source register is the x register of the alias's w one

### sign_extend_alias

```mach
pub fun sign_extend_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the w source register of sxtb, sxth or sxtw from a 64-bit sbfm's x one, false for a value that is no register

### cb_plus_one_base

```mach
pub fun cb_plus_one_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, one less than the alias's, false where the alias holds none

### cb_plus_one_alias

```mach
pub fun cb_plus_one_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1 from the base's, one more, false where the base holds none

### cb_minus_one_base

```mach
pub fun cb_minus_one_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, one more than the alias's, false where the alias holds none

### cb_minus_one_alias

```mach
pub fun cb_minus_one_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1 from the base's, one less, false where the base holds none

### cflt_plus_one_base

```mach
pub fun cflt_plus_one_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 2, one less than the alias's, false where the alias holds none

### cflt_plus_one_alias

```mach
pub fun cflt_plus_one_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 2 from the base's, one more, false where the base holds none

### cflt_minus_one_base

```mach
pub fun cflt_minus_one_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 2, one more than the alias's, false where the alias holds none

### cflt_minus_one_alias

```mach
pub fun cflt_minus_one_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 2 from the base's, one less, false where the base holds none

### movz_32_base

```mach
pub fun movz_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

movz's imm16 and hw of mov on w registers, false where no movz writes the value

### movz_32_alias

```mach
pub fun movz_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the value mov writes of a 32-bit movz, false where imm16 is zero and shifted

### movz_64_base

```mach
pub fun movz_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

movz's imm16 and hw of mov on x registers, false where no movz writes the value

### movz_64_alias

```mach
pub fun movz_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the value mov writes of a 64-bit movz, false where imm16 is zero and shifted

### movn_32_base

```mach
pub fun movn_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

movn's imm16 and hw of mov on w registers, false where movz writes the value or no movn does

### movn_32_alias

```mach
pub fun movn_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the value mov writes of a 32-bit movn, false where imm16 is zero and shifted or all ones

### movn_64_base

```mach
pub fun movn_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

movn's imm16 and hw of mov on x registers, false where movz writes the value or no movn does

### movn_64_alias

```mach
pub fun movn_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the value mov writes of a 64-bit movn, false where imm16 is zero and shifted

### orr_mov_32_base

```mach
pub fun orr_mov_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

whether mov of a 32-bit immediate is orr's, true where no movz or movn writes it

### orr_mov_32_alias

```mach
pub fun orr_mov_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether a 32-bit orr's immediate is preferred as mov, true where no movz or movn writes it

### orr_mov_64_base

```mach
pub fun orr_mov_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

whether mov of a 64-bit immediate is orr's, true where no movz or movn writes it

### orr_mov_64_alias

```mach
pub fun orr_mov_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether a 64-bit orr's immediate is preferred as mov, true where no movz or movn writes it

### invert_8_base

```mach
pub fun invert_8_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, the alias's with its 8 bits inverted, false where the alias holds none

### invert_8_alias

```mach
pub fun invert_8_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1, the base's with its 8 bits inverted, false where the base holds none

### invert_16_base

```mach
pub fun invert_16_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, the alias's with its 16 bits inverted, false where the alias holds none

### invert_16_alias

```mach
pub fun invert_16_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1, the base's with its 16 bits inverted, false where the base holds none

### invert_32_base

```mach
pub fun invert_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, the alias's with its 32 bits inverted, false where the alias holds none

### invert_32_alias

```mach
pub fun invert_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1, the base's with its 32 bits inverted, false where the base holds none

### invert_64_base

```mach
pub fun invert_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base's immediate at operand 1, the alias's with its 64 bits inverted, false where the alias holds none

### invert_64_alias

```mach
pub fun invert_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the alias's immediate at operand 1, the base's with its 64 bits inverted, false where the base holds none

### dupm_mov_16_base

```mach
pub fun dupm_mov_16_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

whether mov of 16-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate

### dupm_mov_16_alias

```mach
pub fun dupm_mov_16_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether dupm of 16-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate

### dupm_mov_32_base

```mach
pub fun dupm_mov_32_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

whether mov of 32-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate

### dupm_mov_32_alias

```mach
pub fun dupm_mov_32_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether dupm of 32-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate

### dupm_mov_64_base

```mach
pub fun dupm_mov_64_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

whether mov of 64-bit elements is dupm's, true where SVEMoveMaskPreferred holds of the immediate

### dupm_mov_64_alias

```mach
pub fun dupm_mov_64_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether dupm of 64-bit elements is preferred as mov, true where SVEMoveMaskPreferred holds of the immediate

### dup_scalar_b_base

```mach
pub fun dup_scalar_b_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's z register and index 0 of mov from the b register, false for a value that is no register

### dup_scalar_b_alias

```mach
pub fun dup_scalar_b_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the b register mov names of dup's element 0, false where the index is not 0

### dup_scalar_h_base

```mach
pub fun dup_scalar_h_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's z register and index 0 of mov from the h register, false for a value that is no register

### dup_scalar_h_alias

```mach
pub fun dup_scalar_h_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the h register mov names of dup's element 0, false where the index is not 0

### dup_scalar_s_base

```mach
pub fun dup_scalar_s_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's z register and index 0 of mov from the s register, false for a value that is no register

### dup_scalar_s_alias

```mach
pub fun dup_scalar_s_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the s register mov names of dup's element 0, false where the index is not 0

### dup_scalar_d_base

```mach
pub fun dup_scalar_d_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's z register and index 0 of mov from the d register, false for a value that is no register

### dup_scalar_d_alias

```mach
pub fun dup_scalar_d_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the d register mov names of dup's element 0, false where the index is not 0

### dup_scalar_q_base

```mach
pub fun dup_scalar_q_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's z register and index 0 of mov from the q register, false for a value that is no register

### dup_scalar_q_alias

```mach
pub fun dup_scalar_q_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

the q register mov names of dup's element 0, false where the index is not 0

### dup_indexed_base

```mach
pub fun dup_indexed_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

dup's mov of an element past 0, which the scalar spelling writes otherwise

### dup_indexed_alias

```mach
pub fun dup_indexed_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether dup is preferred as mov of an indexed element, true where its index is past 0

### lengthen_base

```mach
pub fun lengthen_base(alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

sxtl and uxtl: the shift is 0

### lengthen_alias

```mach
pub fun lengthen_alias(base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether sshll or ushll is preferred as sxtl or uxtl, true where its shift is 0

