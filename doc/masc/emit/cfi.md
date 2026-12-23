[masc](../README.md) / [emit](README.md) / **cfi**

# masc.emit.cfi

call frame facts as calls on the builder, by masc register and by offsets that may scale

a call frame fact is a call shaped like the `.cfi_` directive of the same
name, made on the builder at its cursor: the rule takes effect at the next
statement of the current section, and the builder places it once the layout
is settled. a register is named by its masc identity and numbered from its
row's dwarf column under the object's context, never by a number the caller
holds, and the return address column is mink's (`Arch.unwind.ra`).

an offset is a byte count plus a multiple of a slot's quantity, as a vector
length scales an rvv or sve save slot. it reaches mink as a first-class
scaled rule over the register that measures the quantity, the gauge of its
row under the object's state (`quantity.Gauge`), never as a dwarf expression masc builds.

the builder owns the frame: the canonical frame address its rules leave and
the states they remember (`build.cfa`), so `adjust_cfa_offset` and
`rel_offset` read it there and a direct `build.cfi` caller and these calls
agree. masc writes no frame bytes, mink owns them.

Source: [`src/emit/cfi.mach`](../../../src/emit/cfi.mach)

Uses types from [`masc.build.refusal`](../build/refusal.md), [`masc.build.state`](../build/state.md), [`masc.core.register`](../core/register.md).

| Type | | |
| :--- | :--- | :--- |
| [`Codes`](#codes) | `rec` | the pointer encodings a format's unwind table writes a frame's pointers in, their slot bit aside |
| [`Spelling`](#spelling) | `tag` | how a format's runtime unwind table writes a frame |
| [`Offset`](#offset) | `rec` | bytes fixed plus a multiple of the quantity one slot of the register file binds |

| Functions | |
| :--- | :--- |
| [`spelling`](#spelling-1) | how format `f` of `formats` writes a frame to its runtime unwind table, read from mink's lowering row |
| [`bytes`](#bytes) | an offset of `n` bytes |
| [`number`](#number) | the dwarf number of `reg` under the object's context |
| [`number_within`](#number_within) | the dwarf number of `reg`, or where it has none, of the smallest numbered register it is the lowest bits of, as an unwind code saving arm64's d8 saves the low half of v8, whose number dwarf states |
| [`low_view`](#low_view) | the register of `bits` bits at the lowest bits of the register dwarf number `n` names, itself when it is that wide, as an arm64 unwind code names the d register of the v register whose low half it saves |
| [`numbered`](#numbered) | the register dwarf number `n` names under the object's context, refused when no register the selection admits has it |
| [`start_proc`](#start_proc) | the procedure of the function at `function` begun at the cursor, as `.cfi_startproc` begins one |
| [`end_proc`](#end_proc) | the open procedure ended at the cursor, as `.cfi_endproc` ends one |
| [`def_cfa`](#def_cfa) | the canonical frame address made `reg` plus `off`, as `.cfi_def_cfa` |
| [`def_cfa_register`](#def_cfa_register) | the canonical frame address made an offset from `reg`, its offset kept, as `.cfi_def_cfa_register` |
| [`def_cfa_offset`](#def_cfa_offset) | the canonical frame address made `off` from its register, as `.cfi_def_cfa_offset` |
| [`adjust_cfa_offset`](#adjust_cfa_offset) | the canonical frame address's offset moved by `delta`, as `.cfi_adjust_cfa_offset` |
| [`offset`](#offset-1) | `reg` saved at `off` from the canonical frame address, as `.cfi_offset` |
| [`val_offset`](#val_offset) | `reg`'s value the canonical frame address plus `off`, as `.cfi_val_offset` |
| [`rel_offset`](#rel_offset) | `reg` saved at `off` from the canonical frame address's register, as `.cfi_rel_offset` |
| [`register`](#register) | `reg` saved in `other`, as `.cfi_register` |
| [`restore`](#restore) | `reg`'s rule made the one the frame began with, as `.cfi_restore` |
| [`undefined`](#undefined) | `reg`'s value at the call lost, as `.cfi_undefined` |
| [`same_value`](#same_value) | `reg` holding its value at the call, as `.cfi_same_value` |
| [`remember_state`](#remember_state) | every rule remembered, to be restored by `restore_state`, as `.cfi_remember_state` |
| [`restore_state`](#restore_state) | the rules the last `remember_state` remembered made the rules again, refused when none is remembered, as `.cfi_restore_state` |
| [`negate_ra_state`](#negate_ra_state) | whether the return address is signed flipped, as `.cfi_negate_ra_state`, refused on an architecture whose table states no such rule |
| [`escape`](#escape) | the `n` call frame instruction bytes at `p` as written, as `.cfi_escape`, which only dwarf formats encode |
| [`personality`](#personality) | the open procedure's personality routine, the function at `target`, or with `indirect` a slot of the object at `target` that holds its address, as `.cfi_personality` |
| [`lsda`](#lsda) | the open procedure's language specific data, at `target`, or with `indirect` a slot of the object at `target` that holds its address, as `.cfi_lsda` |
| [`sections`](#sections) | the tables every procedure is written to, in place of the format's default, as `.cfi_sections` |
| [`signal_frame`](#signal_frame) | the open procedure made a signal handler's, as `.cfi_signal_frame` |
| [`return_column`](#return_column) | the return address column stated as `reg`, as `.cfi_return_column`: the column is the architecture's in mink's frame model, so only that one is taken, and it states nothing more |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_NUMBER` | `str` | `"register with no dwarf number under the object's context"` |  |
| `NO_COLUMN` | `str` | `"dwarf number no register of the object's context has"` |  |
| `NO_REGISTER` | `str` | `"register the object's selection does not admit"` |  |
| `NO_SCALE` | `str` | `"offset that scales by a slot that binds no quantity under the object's context"` |  |
| `NO_GAUGE` | `str` | `"offset that scales by a quantity no register measures under the object's state"` |  |
| `UNEVEN` | `str` | `"offset that scales by a share of its quantity that is no whole count of its register"` |  |
| `MIXED` | `str` | `"offsets that scale by two quantities, which no one rule adds"` |  |
| `NO_SCALED` | `str` | `"value rule at a scaled offset, which mink's frame model has no rule for"` |  |
| `RETURN` | `str` | `"return address column other than the architecture's, which mink's frame model holds"` |  |
| `NO_FRAME` | `str` | `"rule where no frame is begun"` |  |

## Types

### Codes

```mach
pub rec Codes {
    personality: opt[u8];
    lsda:        opt[u8];
}
```

the pointer encodings a format's unwind table writes a frame's pointers in, their slot bit aside

| Field | Type | |
| :--- | :--- | :--- |
| `personality` | `opt[u8]` | a personality routine's, none for a table that writes none |
| `lsda` | `opt[u8]` | language specific data's, likewise |

### Spelling

```mach
pub tag Spelling: u8 {
    unstated;
    dwarf: Codes;
    windows;
}
```

how a format's runtime unwind table writes a frame

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | by no directive the text states |
| `dwarf` | `Codes` | as the call frame directives state it, its pointers in these encodings |
| `windows` |  | as the windows unwind codes state it |

### Offset

```mach
pub rec Offset {
    fixed: i64;
    per:   i64;
    scale: u8;
}
```

bytes fixed plus a multiple of the quantity one slot of the register file binds

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `i64` | the bytes no quantity changes |
| `per` | `i64` | the bytes for each unit of the quantity's multiplier, 0 when none scales |
| `scale` | `u8` | the slot whose quantity scales it, read only when `per` is nonzero |

## Functions

### spelling

```mach
pub fun spelling(formats: *mink.format.registry.Registry, f: *mink.catalog.format.Format) Spelling
```

how format `f` of `formats` writes a frame to its runtime unwind table, read from mink's lowering row. a compact table
states the dwarf table it falls back to

### bytes

```mach
pub fun bytes(n: i64) Offset
```

an offset of `n` bytes

### number

```mach
pub fun number(b: *masc.build.state.Builder, reg: masc.core.register.Id) res[u16, masc.build.refusal.Refusal]
```

the dwarf number of `reg` under the object's context

### number_within

```mach
pub fun number_within(b: *masc.build.state.Builder, reg: masc.core.register.Id) res[u16, masc.build.refusal.Refusal]
```

the dwarf number of `reg`, or where it has none, of the smallest numbered register it is the lowest bits of, as an
unwind code saving arm64's d8 saves the low half of v8, whose number dwarf states

### low_view

```mach
pub fun low_view(b: *masc.build.state.Builder, n: u16, bits: u64) res[masc.core.register.Id, masc.build.refusal.Refusal]
```

the register of `bits` bits at the lowest bits of the register dwarf number `n` names, itself when it is that wide, as
an arm64 unwind code names the d register of the v register whose low half it saves

### numbered

```mach
pub fun numbered(b: *masc.build.state.Builder, n: u32) res[masc.core.register.Id, masc.build.refusal.Refusal]
```

the register dwarf number `n` names under the object's context, refused when no register the selection admits has it

### start_proc

```mach
pub fun start_proc(b: *masc.build.state.Builder, function: masc.build.state.Label) err[masc.build.refusal.Refusal]
```

the procedure of the function at `function` begun at the cursor, as `.cfi_startproc` begins one

### end_proc

```mach
pub fun end_proc(b: *masc.build.state.Builder) err[masc.build.refusal.Refusal]
```

the open procedure ended at the cursor, as `.cfi_endproc` ends one

### def_cfa

```mach
pub fun def_cfa(b: *masc.build.state.Builder, reg: masc.core.register.Id, off: Offset) err[masc.build.refusal.Refusal]
```

the canonical frame address made `reg` plus `off`, as `.cfi_def_cfa`

### def_cfa_register

```mach
pub fun def_cfa_register(b: *masc.build.state.Builder, reg: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

the canonical frame address made an offset from `reg`, its offset kept, as `.cfi_def_cfa_register`

### def_cfa_offset

```mach
pub fun def_cfa_offset(b: *masc.build.state.Builder, off: Offset) err[masc.build.refusal.Refusal]
```

the canonical frame address made `off` from its register, as `.cfi_def_cfa_offset`

### adjust_cfa_offset

```mach
pub fun adjust_cfa_offset(b: *masc.build.state.Builder, delta: Offset) err[masc.build.refusal.Refusal]
```

the canonical frame address's offset moved by `delta`, as `.cfi_adjust_cfa_offset`

### offset

```mach
pub fun offset(b: *masc.build.state.Builder, reg: masc.core.register.Id, off: Offset) err[masc.build.refusal.Refusal]
```

`reg` saved at `off` from the canonical frame address, as `.cfi_offset`

### val_offset

```mach
pub fun val_offset(b: *masc.build.state.Builder, reg: masc.core.register.Id, off: Offset) err[masc.build.refusal.Refusal]
```

`reg`'s value the canonical frame address plus `off`, as `.cfi_val_offset`

### rel_offset

```mach
pub fun rel_offset(b: *masc.build.state.Builder, reg: masc.core.register.Id, off: Offset) err[masc.build.refusal.Refusal]
```

`reg` saved at `off` from the canonical frame address's register, as `.cfi_rel_offset`

### register

```mach
pub fun register(b: *masc.build.state.Builder, reg: masc.core.register.Id, other: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

`reg` saved in `other`, as `.cfi_register`

### restore

```mach
pub fun restore(b: *masc.build.state.Builder, reg: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

`reg`'s rule made the one the frame began with, as `.cfi_restore`

### undefined

```mach
pub fun undefined(b: *masc.build.state.Builder, reg: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

`reg`'s value at the call lost, as `.cfi_undefined`

### same_value

```mach
pub fun same_value(b: *masc.build.state.Builder, reg: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

`reg` holding its value at the call, as `.cfi_same_value`

### remember_state

```mach
pub fun remember_state(b: *masc.build.state.Builder) err[masc.build.refusal.Refusal]
```

every rule remembered, to be restored by `restore_state`, as `.cfi_remember_state`

### restore_state

```mach
pub fun restore_state(b: *masc.build.state.Builder) err[masc.build.refusal.Refusal]
```

the rules the last `remember_state` remembered made the rules again, refused when none is remembered, as
`.cfi_restore_state`

### negate_ra_state

```mach
pub fun negate_ra_state(b: *masc.build.state.Builder) err[masc.build.refusal.Refusal]
```

whether the return address is signed flipped, as `.cfi_negate_ra_state`, refused on an architecture whose table states no
such rule

### escape

```mach
pub fun escape(b: *masc.build.state.Builder, p: *u8, n: usize) err[masc.build.refusal.Refusal]
```

the `n` call frame instruction bytes at `p` as written, as `.cfi_escape`, which only dwarf formats encode

### personality

```mach
pub fun personality(b: *masc.build.state.Builder, target: masc.build.state.Label, indirect: bool) err[masc.build.refusal.Refusal]
```

the open procedure's personality routine, the function at `target`, or with `indirect` a slot of the object at
`target` that holds its address, as `.cfi_personality`

### lsda

```mach
pub fun lsda(b: *masc.build.state.Builder, target: masc.build.state.Label, indirect: bool) err[masc.build.refusal.Refusal]
```

the open procedure's language specific data, at `target`, or with `indirect` a slot of the object at `target` that
holds its address, as `.cfi_lsda`

### sections

```mach
pub fun sections(b: *masc.build.state.Builder, to: mink.model.frame.Destinations)
```

the tables every procedure is written to, in place of the format's default, as `.cfi_sections`. a table the format
does not offer is refused when the object is written

### signal_frame

```mach
pub fun signal_frame(b: *masc.build.state.Builder) err[masc.build.refusal.Refusal]
```

the open procedure made a signal handler's, as `.cfi_signal_frame`

### return_column

```mach
pub fun return_column(b: *masc.build.state.Builder, reg: masc.core.register.Id) err[masc.build.refusal.Refusal]
```

the return address column stated as `reg`, as `.cfi_return_column`: the column is the architecture's in mink's frame
model, so only that one is taken, and it states nothing more

