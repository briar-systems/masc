[masc](../README.md) / [disasm](README.md) / **fixups**

# masc.disasm.fixups

Source: [`src/disasm/fixups.mach`](../../../src/disasm/fixups.mach)

Uses types from [`masc.core.operand`](../core/operand.md).

| Functions | |
| :--- | :--- |
| [`first_bound`](#first_bound) | the first of the bindings of relocation kind `kind`, a binary search of the bound kinds, len when none |
| [`kind_of`](#kind_of) | the relocation kind an object read holds where fixup kind `fixup` was written on the object's architecture, nil for none |
| [`written_kind`](#written_kind) | the relocation kind fixup kind `fixup` is bound to on the object's architecture, which the builder writes, nil for none |
| [`read_back`](#read_back) | the kind the object's format reads back the record it writes relocation kind `kind` by: `kind` itself, else the kind of the one row that reads that record's key, as a key several kinds are written by reads back as one of them |
| [`fixup_for`](#fixup_for) | the fixup kind relocation kind `kind` takes on an operand of default fixup kind `default`: the default itself, else one a specifier of the syntax spells there under the dialect's format, or the kind such a one refines into it, else the first bound to it, as the kind it refines when it refines one, NO_FIXUP for none |
| [`written_as`](#written_as) | the fixup kind `kind` is written as where its symbol states `addend`, as the builder writes it: its binding's added kind on the object's architecture and the dialect's format where the addend is not zero (`core_fixup.Binding.added`), else itself |
| [`stated_as`](#stated_as) | the kind a symbol states with `addend` in an operand of default `default`, whose bare symbol the encoder gives `own`, so the builder writes relocation kind `kind`, from `f`, the kind found for it: none when a bare symbol is written so, as elf's pc32 of a branch to `foo+8`, else `f` when it is written so, else another kind of `kind` a specifier spells there that is written as itself under the addend, as `@PLT` of a branch to `foo@PLT+4`, else `f` |
| [`binds`](#binds) | whether relocation kind `kind` is bound to fixup kind `fixup` |
| [`symbolic`](#symbolic) | `v` holding symbol `sym` in place of its number: a memory value's displacement, any other value whole |
| [`holds_symbol`](#holds_symbol) | whether `v` names a symbol |

---

## Functions

### first_bound

```mach
pub fun first_bound(d: *Disasm, kind: *mink.model.reloc.Kind) usize
```

the first of the bindings of relocation kind `kind`, a binary search of the bound kinds, len when none

### kind_of

```mach
pub fun kind_of(d: *Disasm, fixup: masc.core.operand.FixupKind) *mink.model.reloc.Kind
```

the relocation kind an object read holds where fixup kind `fixup` was written on the object's architecture, nil for
none

### written_kind

```mach
pub fun written_kind(d: *Disasm, fixup: masc.core.operand.FixupKind) *mink.model.reloc.Kind
```

the relocation kind fixup kind `fixup` is bound to on the object's architecture, which the builder writes, nil for
none

### read_back

```mach
pub fun read_back(d: *Disasm, kind: *mink.model.reloc.Kind) *mink.model.reloc.Kind
```

the kind the object's format reads back the record it writes relocation kind `kind` by: `kind` itself, else the kind
of the one row that reads that record's key, as a key several kinds are written by reads back as one of them

### fixup_for

```mach
pub fun fixup_for(d: *Disasm, kind: *mink.model.reloc.Kind, default: masc.core.operand.FixupKind) masc.core.operand.FixupKind
```

the fixup kind relocation kind `kind` takes on an operand of default fixup kind `default`: the default itself, else
one a specifier of the syntax spells there under the dialect's format, or the kind such a one refines into it, else
the first bound to it, as the kind it refines when it refines one, NO_FIXUP for none

### written_as

```mach
pub fun written_as(d: *Disasm, kind: masc.core.operand.FixupKind, addend: i64) masc.core.operand.FixupKind
```

the fixup kind `kind` is written as where its symbol states `addend`, as the builder writes it: its binding's added
kind on the object's architecture and the dialect's format where the addend is not zero
(`core_fixup.Binding.added`), else itself

### stated_as

```mach
pub fun stated_as(d: *Disasm, kind: *mink.model.reloc.Kind, default: masc.core.operand.FixupKind, own: masc.core.operand.FixupKind, f: masc.core.operand.FixupKind, addend: i64) masc.core.operand.FixupKind
```

the kind a symbol states with `addend` in an operand of default `default`, whose bare symbol the encoder gives `own`,
so the builder writes relocation kind `kind`, from `f`, the kind found for it: none when a bare symbol is written so,
as elf's pc32 of a branch to `foo+8`, else `f` when it is written so, else another kind of `kind` a specifier spells
there that is written as itself under the addend, as `@PLT` of a branch to `foo@PLT+4`, else `f`

### binds

```mach
pub fun binds(d: *Disasm, kind: *mink.model.reloc.Kind, fixup: masc.core.operand.FixupKind) bool
```

whether relocation kind `kind` is bound to fixup kind `fixup`

### symbolic

```mach
pub fun symbolic(v: masc.core.operand.Value, sym: masc.core.operand.Symbol) masc.core.operand.Value
```

`v` holding symbol `sym` in place of its number: a memory value's displacement, any other value whole

### holds_symbol

```mach
pub fun holds_symbol(v: *masc.core.operand.Value) bool
```

whether `v` names a symbol

