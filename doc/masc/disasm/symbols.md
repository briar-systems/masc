[masc](../README.md) / [disasm](README.md) / **symbols**

# masc.disasm.symbols

the symbol declarations of a disassembly, and the link directives it does not state

Source: [`src/disasm/symbols.mach`](../../../src/disasm/symbols.mach)

Uses types from [`masc.core.set`](../core/set.md), [`masc.format.dialect`](../format/dialect.md).

| Type | | |
| :--- | :--- | :--- |
| [`Left`](#left) | `rec` | how much of a kind an object holds that its text does not state |

| Functions | |
| :--- | :--- |
| [`raised`](#raised) | whether section `i` is one the object's format holds its traits in with no bytes of its own, as elf's build attributes once read into the object's traits: what it held is the traits', which `unwritten` reports and the assembler raises a section of its name into, so the text never states it |
| [`unstated`](#unstated) | section `i` of the traits left out of the text, refused when a label or a relocation is in it |
| [`significance`](#significance) | the `.addrsig` of each symbol whose address the object states significant (mink.format.significance), one of none where it states that no symbol's is, nothing where it states no significance |
| [`release_line`](#release_line) | the line that states the system and versions the object is built for, none where the text cannot (`release_of`) |
| [`find_bits`](#find_bits) | what the text states of each section and symbol by bits of the format's own, found for the statements that print it |
| [`declare`](#declare) | the declarations of symbol `i`: its source file, binding, visibility, type, size, and a value it is given |
| [`unwritten_facts`](#unwritten_facts) | what object `o` holds that its text in the dialect `d` does not state, appended to `out` a row for each kind it holds: the kinds of fact in the dialect's order, one for all of no kind it names, what the neutral object holds in fields of its own, and its mapping symbols where the pair in `formats` does not expect them, so the assembler does not write them again |
| [`unwritten`](#unwritten) | the traits of object `o` that its text in set `s` does not state, which the caller gives the assembler again, as the abi row and the trait rows `build.traits` and `build.state` take |

---

## Types

### Left

```mach
pub rec Left {
    kind:  *masc.format.dialect.Unstated;
    count: u64;
}
```

how much of a kind an object holds that its text does not state

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `*masc.format.dialect.Unstated` | the kind, as the dialect names it |
| `count` | `u64` | how many |

## Functions

### raised

```mach
pub fun raised(d: *Disasm, i: u32) bool
```

whether section `i` is one the object's format holds its traits in with no bytes of its own, as elf's build attributes
once read into the object's traits: what it held is the traits', which `unwritten` reports and the assembler raises
a section of its name into, so the text never states it

### unstated

```mach
pub fun unstated(d: *Disasm, i: u32) err[mink.base.fail.Fail]
```

section `i` of the traits left out of the text, refused when a label or a relocation is in it. a mapping symbol in it,
as the `$d` over the data of `.riscv.attributes`, is the assembler's to write, as every mark is, so
the text leaves it as it leaves the section

### significance

```mach
pub fun significance(d: *Disasm) err[mink.base.fail.Fail]
```

the `.addrsig` of each symbol whose address the object states significant (mink.format.significance), one of none
where it states that no symbol's is, nothing where it states no significance. a significant symbol the text names by
no label, a section's or a nameless one, is refused

### release_line

```mach
pub fun release_line(d: *Disasm)
```

the line that states the system and versions the object is built for, none where the text cannot (`release_of`)

### find_bits

```mach
pub fun find_bits(d: *Disasm) err[mink.base.fail.Fail]
```

what the text states of each section and symbol by bits of the format's own, found for the statements that print it

### declare

```mach
pub fun declare(d: *Disasm, i: u32) err[mink.base.fail.Fail]
```

the declarations of symbol `i`: its source file, binding, visibility, type, size, and a value it is given

### unwritten_facts

```mach
pub fun unwritten_facts(formats: *mink.format.registry.Registry, d: *masc.format.dialect.Dialect, o: *mink.model.object.Object, out: *std.collections.vector.Vector[Left]) bool
```

what object `o` holds that its text in the dialect `d` does not state, appended to `out` a row for each kind it holds:
the kinds of fact in the dialect's order, one for all of no kind it names, what the neutral object holds in fields of
its own, and its mapping symbols where the pair in `formats` does not expect them, so the assembler does not write
them again

| Parameter | |
| :--- | :--- |
| **returns** | whether memory held them |

### unwritten

```mach
pub fun unwritten(s: *masc.core.set.Set, o: *mink.model.object.Object, given: *mink.catalog.arch.Abi, out: *std.collections.vector.Vector[mink.catalog.trait.Trait]) res[opt[*mink.catalog.arch.Abi], mink.base.fail.Fail]
```

the traits of object `o` that its text in set `s` does not state, which the caller gives the assembler again, as the
abi row and the trait rows `build.traits` and `build.state` take. the object's conventions are `given`, the row its
target names, when the object holds its every setting, and that row is the caller's already, so none is answered for
it. otherwise they are the first row of the object's architecture whose every setting it holds, none when no row's
are, and every trait the object states that is neither that
row's nor of an axis the text states is appended to `out`: the text states a derived axis by the code it writes, an
axis an instruction of the set states by that instruction (`stating`), as spir-v's OpMemoryModel its addressing and
memory models, and the architecture row a fixed one. a text the object holds is borrowed from its store

| Parameter | |
| :--- | :--- |
| **returns** | the abi row, or MEMORY with `out` as it was |

