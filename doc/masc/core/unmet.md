[masc](../README.md) / [core](README.md) / **unmet**

# masc.core.unmet

what a context leaves unmet of a requirement, and the one wording of a requirement and of what it leaves unmet

a refusal names what it needed through these: an atom by its extension's name or as its axis, `=` and its value,
a requirement as every alternative with the atoms the context lacks, and a diagnostic refused under a context with
the requirement it needed. `Unmet` holds that by value, so a refusal outlives the context it was
refused under and is worded the same wherever it is spelled.

Source: [`src/core/unmet.mach`](../../../src/core/unmet.mach)

Uses types from [`masc.core.diagnostic`](diagnostic.md), [`masc.core.extension`](extension.md), [`masc.core.requirement`](requirement.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unmet`](#unmet) | `rec` | what a refusal needed that the context it was refused under did not hold, by value, so it outlives that context |

| Functions | |
| :--- | :--- |
| [`spell_atom`](#spell_atom) | atom `id` named onto `out`: an extension by its name, a state value as its axis, `=` and its value, as `xlen=64` |
| [`spell_diagnostic`](#spell_diagnostic) | the diagnostic `d` spelled onto `out`: its message, and what its refusal needed when it names a requirement, worded by `spell_unmet` against `ctx`, the context `d` was refused under |
| [`spell_because`](#spell_because) | what a refused message needed spelled onto `out` after it, in parentheses as `spell_unmet` words it, nothing where `ctx` meets `required` |
| [`switched`](#switched) | whether all `u` needs is another value of one axis code switches by a directive and no register holds, as x86's width: no selection meets it, only switching the code to one of its values, as a far jump to an immediate pointer needs width=16 or width=32 and has no form in 64-bit code |
| [`nothing_unmet`](#nothing_unmet) | the unmet requirement of a refusal that needed nothing |
| [`unmet`](#unmet-1) | `required` resolved against the context into `out`, every alternative no other makes redundant kept with the atoms of its `all` the context lacks and those of its `none` it holds |
| [`spell_unmet`](#spell_unmet) | the unmet requirement `u` spelled onto `out` as every alternative with the atoms of its `all` the context it was resolved against does not hold and those of its `none` it does, as "needs zbb, or zbkb", "needs a and b, or c" or "needs c and no zcd" |
| [`spell_choices`](#spell_choices) | what selecting meets `u` spelled onto `out`, every alternative with the atoms it lacks, as "zbb, or zbkb", "a and b, or c" or "c and no zcd": the words `spell_unmet` puts after "needs", for a caller that says what to select |
| [`spell_refusal`](#spell_refusal) | the refusal worded `message` that needed `u` spelled onto `out`: its message, and what it needed when it needed anything, worded by `spell_unmet` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNMET_ALTERNATIVES` | `u32` | `16` | how many alternatives, and how many atoms across them, an unmet requirement holds |
| `UNMET_IDS` | `u32` | `64` |  |

## Types

### Unmet

```mach
pub rec Unmet {
    catalog: *masc.core.extension.Catalog;
    axes:    *masc.core.state.Axes;
    ids:     [UNMET_IDS]masc.core.requirement.Id;
    without: u64;
    ends:    [UNMET_ALTERNATIVES]u32;
    len:     u32;
}
```

what a refusal needed that the context it was refused under did not hold, by value, so it outlives that context

| Field | Type | |
| :--- | :--- | :--- |
| `catalog` | `*masc.core.extension.Catalog` | the catalog the extensions are rows of, nil when nothing was needed |
| `axes` | `*masc.core.state.Axes` | the axes that number the state atoms after it |
| `ids` | `[UNMET_IDS]masc.core.requirement.Id` | the atoms each alternative needs that the context lacked, and the atoms of its `none` the context held, alternative after alternative |
| `without` | `u64` | one bit per entry of `ids`, set for an atom of a `none` the context held |
| `ends` | `[UNMET_ALTERNATIVES]u32` | where each alternative's atoms end in `ids` |
| `len` | `u32` | how many alternatives there are, none when the refusal needed nothing |

## Functions

### spell_atom

```mach
pub fun spell_atom(catalog: *masc.core.extension.Catalog, axes: *masc.core.state.Axes, id: masc.core.requirement.Id, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

atom `id` named onto `out`: an extension by its name, a state value as its axis, `=` and its value, as `xlen=64`

### spell_diagnostic

```mach
pub fun spell_diagnostic(ctx: *masc.core.state.Context, d: *masc.core.diagnostic.Diagnostic, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the diagnostic `d` spelled onto `out`: its message, and what its refusal needed when it names a requirement, worded by
`spell_unmet` against `ctx`, the context `d` was refused under

### spell_because

```mach
pub fun spell_because(ctx: *masc.core.state.Context, required: masc.core.requirement.Requirement, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

what a refused message needed spelled onto `out` after it, in parentheses as `spell_unmet` words it, nothing
where `ctx` meets `required`

### switched

```mach
pub fun switched(u: *Unmet) bool
```

whether all `u` needs is another value of one axis code switches by a directive and no register holds, as x86's
width: no selection meets it, only switching the code to one of its values, as a far jump to an immediate pointer
needs width=16 or width=32 and has no form in 64-bit code

### nothing_unmet

```mach
pub fun nothing_unmet() Unmet
```

the unmet requirement of a refusal that needed nothing

### unmet

```mach
pub fun unmet(ctx: *masc.core.state.Context, required: masc.core.requirement.Requirement, out: *Unmet) bool
```

`required` resolved against the context into `out`, every alternative no other makes redundant kept with the atoms of
its `all` the context lacks and those of its `none` it holds. a requirement the context meets resolves to nothing

| Parameter | |
| :--- | :--- |
| **returns** | false when `required` is met, or has more alternatives or unmet atoms than an unmet requirement holds, with `out` then holding nothing |

### spell_unmet

```mach
pub fun spell_unmet(u: *Unmet, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the unmet requirement `u` spelled onto `out` as every alternative with the atoms of its `all` the context it was
resolved against does not hold and those of its `none` it does, as "needs zbb, or zbkb", "needs a and b, or c" or
"needs c and no zcd". the one wording of an unmet requirement, whoever refuses

### spell_choices

```mach
pub fun spell_choices(u: *Unmet, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

what selecting meets `u` spelled onto `out`, every alternative with the atoms it lacks, as "zbb, or zbkb", "a and b,
or c" or "c and no zcd": the words `spell_unmet` puts after "needs", for a caller that says what to select

### spell_refusal

```mach
pub fun spell_refusal(message: str, u: *Unmet, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the refusal worded `message` that needed `u` spelled onto `out`: its message, and what it needed when it needed
anything, worded by `spell_unmet`

