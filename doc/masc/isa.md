[masc](README.md) / **isa**

# masc.isa

the registration of instruction sets, one module per set beside this one

the registry lists every set's record, one line each, and is read by
architecture through `find`. it lives above the core because it names every
set module, and each set module builds on the core.

it also checks a target mink's catalog resolved against the set serving its
architecture: mink checks the target's spelling and rows, and masc owns the
extension names, conflicts and implications of its instruction set, so a
tool runs `check` once, right after mink's `resolve`, reads its refusal as it
reads one of `resolve`, and keeps the closed selection it gives.

Source: [`src/isa.mach`](../../src/isa.mach)

Uses types from [`masc.core.extension`](core/extension.md), [`masc.core.set`](core/set.md).

| Type | | |
| :--- | :--- | :--- |
| [`Registry`](#registry) | `rec` | registered sets, each held by pointer |
| [`Reader`](#reader) | `tag` | which registered sets read a spelling as a selection |
| [`Checked`](#checked) | `rec` | the set serving a target's architecture and the closed selection it holds of the target's instruction set and extensions, which `dnit` gives back |

| Functions | |
| :--- | :--- |
| [`find`](#find) | the set of `registry` serving `arch` |
| [`reader`](#reader-1) | the set of `registry` whose catalog reads `spelling` as a selection, as an inline block's head names the set its body is written in |
| [`dnit`](#dnit) | give back what `c` holds |
| [`check`](#check) | the instruction set and extensions of the target `t`, as mink's catalog resolved it, checked once against the catalog of the registered set serving its architecture, and the closed selection they make, held in `a`, which the caller releases |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REGISTRY` | `Registry` | `Registry{...}` |  |

## Types

### Registry

```mach
pub rec Registry {
    sets:  **masc.core.set.Set;
    count: u32;
}
```

registered sets, each held by pointer

### Reader

```mach
pub tag Reader: u8 {
    none;
    many;
    one: *masc.core.set.Set;
}
```

which registered sets read a spelling as a selection

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no set reads it |
| `many` |  | more than one set reads it |
| `one` | `*masc.core.set.Set` | the one set that reads it |

### Checked

```mach
pub rec Checked {
    set:       *masc.core.set.Set;
    arch:      *masc.core.set.Arch;
    selection: masc.core.extension.Selection;
}
```

the set serving a target's architecture and the closed selection it holds of the target's instruction set and
extensions, which `dnit` gives back

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `*masc.core.set.Set` | the registered set serving the architecture |
| `arch` | `*masc.core.set.Arch` | the set's row of the architecture |
| `selection` | `masc.core.extension.Selection` | the selection, closed under the catalog's implications |

## Functions

### find

```mach
pub fun find(registry: *Registry, arch: *mink.catalog.arch.Arch) opt[*masc.core.set.Set]
```

the set of `registry` serving `arch`

### reader

```mach
pub fun reader(a: *std.allocator.Allocator, registry: *Registry, spelling: str) res[Reader, std.allocator.Error]
```

the set of `registry` whose catalog reads `spelling` as a selection, as an inline block's head names the set its
body is written in. a spelling whose extensions conflict is read by its set all the same

### dnit

```mach
pub fun dnit(c: *Checked)
```

give back what `c` holds

### check

```mach
pub fun check(a: *std.allocator.Allocator, t: *mink.catalog.target.Target) res[opt[Checked], mink.base.fail.Fail]
```

the instruction set and extensions of the target `t`, as mink's catalog resolved it, checked once against the
catalog of the registered set serving its architecture, and the closed selection they make, held in `a`, which the
caller releases. a tool runs it once, right after mink's `resolve`, and every later step takes the selection it
gives rather than selecting again

| Parameter | |
| :--- | :--- |
| **returns** | the set and selection, none for an architecture no registered set serves where the target states no isa and no ext, or a refusal in the shape of mink's catalog's: of part isa, for an isa the set's selection syntax refuses, or one the architecture takes from no registered set, or a selection masc could not hold; of part extension, for an ext the set's catalog does not name, accepting every name it does, an ext on an architecture no registered set serves, or one the selection's closure holds that conflicts with another |

