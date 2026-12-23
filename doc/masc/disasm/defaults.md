[masc](../README.md) / [disasm](README.md) / **defaults**

# masc.disasm.defaults

the settings an object holds by default, and the facts of it that no text of its sections states

Source: [`src/disasm/defaults.mach`](../../../src/disasm/defaults.mach)

Uses types from [`masc.core.set`](../core/set.md).

| Functions | |
| :--- | :--- |
| [`holds_row`](#holds_row) | whether object `o` holds every setting of abi row `row` |
| [`conventions_of`](#conventions_of) | the first abi row of the object's architecture whose every setting the object holds, none when no row's are |
| [`borrowed_setting`](#borrowed_setting) | setting `s` of object `o` with the bytes it holds in the object's store borrowed |
| [`stated`](#stated) | the facts of the object no text of its sections states, refused |
| [`serves`](#serves) | whether the set serves `arch` |
| [`defaulted`](#defaulted) | the default definition of weak external `sym`, written as its own definition, none for a symbol with no such |
| [`fold_defaults`](#fold_defaults) | each weak external whose fallback is the dialect's weak search to a global `.weak.<name>.default.<object>` of its own kind, that no relocation names, which a bare `.weak <name>` states: the default is then written as the name's own definition, or not at all when it is the absolute zero of a name never defined |
| [`restate_literals`](#restate_literals) | each coff literal comdat restated by the keyed directive that makes it (`restated_literal`), its leader named by the label at its place |
| [`privately`](#privately) | whether `name` starts with the dialect's private spelling, which the assembler keeps out of its symbol table unless a relocation names it |

---

## Functions

### holds_row

```mach
pub fun holds_row(o: *mink.model.object.Object, row: *mink.catalog.arch.Abi) bool
```

whether object `o` holds every setting of abi row `row`

### conventions_of

```mach
pub fun conventions_of(o: *mink.model.object.Object) opt[*mink.catalog.arch.Abi]
```

the first abi row of the object's architecture whose every setting the object holds, none when no row's are

### borrowed_setting

```mach
pub fun borrowed_setting(o: *mink.model.object.Object, s: mink.catalog.trait.Setting) mink.catalog.trait.Setting
```

setting `s` of object `o` with the bytes it holds in the object's store borrowed

### stated

```mach
pub fun stated(o: *mink.model.object.Object) err[mink.base.fail.Fail]
```

the facts of the object no text of its sections states, refused

### serves

```mach
pub fun serves(s: *masc.core.set.Set, arch: *mink.catalog.arch.Arch) bool
```

whether the set serves `arch`

### defaulted

```mach
pub fun defaulted(d: *Disasm, sym: *mink.model.object.Symbol) opt[u32]
```

the default definition of weak external `sym`, written as its own definition, none for a symbol with no such

### fold_defaults

```mach
pub fun fold_defaults(d: *Disasm) err[mink.base.fail.Fail]
```

each weak external whose fallback is the dialect's weak search to a global `.weak.<name>.default.<object>` of its own kind, that
no relocation names, which a bare `.weak <name>` states: the default is then written as the name's own definition, or
not at all when it is the absolute zero of a name never defined

### restate_literals

```mach
pub fun restate_literals(d: *Disasm) err[mink.base.fail.Fail]
```

each coff literal comdat restated by the keyed directive that makes it (`restated_literal`), its leader named by the
label at its place

### privately

```mach
pub fun privately(d: *Disasm, name: View) bool
```

whether `name` starts with the dialect's private spelling, which the assembler keeps out of its symbol table unless a
relocation names it

