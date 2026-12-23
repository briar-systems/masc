[masc](../README.md) / [codec](README.md) / **narrow**

# masc.codec.narrow

a view a source dialect scopes for the statements after it: a selection narrowed from another, its context and its
view of the register file

a narrowing is a selection less the extensions the dialect's narrowing
directives in force remove, each with every member that implies it, so the
narrowed selection stays closed. the selection narrowed is the object's, or one the
source restates, which may hold what the object's does not, as risc-v's
`.option arch, +zbb` widens the selection for a stretch of code. the context
holds the state values it is made at, as a dialect's state directives set
them, but for those the selection's spelling states.
it is held on the heap: its context points at its selection and its view,
and the builder and the disassembler keep the context by pointer for as long
as what they write under it.

Source: [`src/codec/narrow.mach`](../../../src/codec/narrow.mach)

Uses types from [`masc.core.extension`](../core/extension.md), [`masc.core.register`](../core/register.md), [`masc.core.requirement`](../core/requirement.md), [`masc.core.source`](../core/source.md), [`masc.core.state`](../core/state.md).

| Type | | |
| :--- | :--- | :--- |
| [`Narrowed`](#narrowed) | `rec` | a narrowed selection, its view and its context |

| Functions | |
| :--- | :--- |
| [`narrows`](#narrows) | whether removing `ids` takes anything from `s` |
| [`lifts`](#lifts) | whether narrowing directive `i` of `all` takes from selection `s`, which holds every extension of `ids`, one of them, so a widening of `ids` lifts it, as `.option rvc` lifts `.option norvc`, or why the allocator could not say |
| [`lifting`](#lifting) | the index of the directive of `all` that ends narrowing `i` of selection `s`: a widening of what `s` holds that the narrowing takes away, none when the dialect has none, or why the allocator could not say |
| [`lifted`](#lifted) | the narrowings of `all` that `active` marks by their index, over `s`, which holds every extension of `ids`, less each one that would take one of them away, as a widening of `ids` lifts them, or why the allocator could not say |
| [`init`](#init) | the context `base` narrowed by each narrowing directive of `all` that `active` marks by its index, which `dnit` gives back |
| [`from`](#from) | the view of `file` under `selection` at state `values` over the axes and stream of `at`, but for the values the selection's spelling states, narrowed by each narrowing directive of `all` that `active` marks by its index, as a selection a source restates is narrowed, which `dnit` gives back |
| [`dnit`](#dnit) | everything `n` holds given back |

---

## Types

### Narrowed

```mach
pub rec Narrowed {
    selection: masc.core.extension.Selection;
    available: masc.core.register.Available;
    context:   masc.core.state.Context;
}
```

a narrowed selection, its view and its context

| Field | Type | |
| :--- | :--- | :--- |
| `selection` | `masc.core.extension.Selection` | the narrowed selection, its own copy |
| `available` | `masc.core.register.Available` | its view of the register file |
| `context` | `masc.core.state.Context` | its context, pointing at `selection` and `available` |

## Functions

### narrows

```mach
pub fun narrows(s: *masc.core.extension.Selection, ids: masc.core.requirement.Ids) bool
```

whether removing `ids` takes anything from `s`

### lifts

```mach
pub fun lifts(a: *std.allocator.Allocator, all: masc.core.source.Directives, i: u32, s: *masc.core.extension.Selection, ids: masc.core.requirement.Ids) res[bool, std.allocator.Error]
```

whether narrowing directive `i` of `all` takes from selection `s`, which holds every extension of `ids`, one of them,
so a widening of `ids` lifts it, as `.option rvc` lifts `.option norvc`, or why the allocator could not say

### lifting

```mach
pub fun lifting(a: *std.allocator.Allocator, all: masc.core.source.Directives, i: u32, s: *masc.core.extension.Selection) res[opt[u32], std.allocator.Error]
```

the index of the directive of `all` that ends narrowing `i` of selection `s`: a widening of what `s` holds that the
narrowing takes away, none when the dialect has none, or why the allocator could not say

### lifted

```mach
pub fun lifted(a: *std.allocator.Allocator, all: masc.core.source.Directives, active: u64, s: *masc.core.extension.Selection, ids: masc.core.requirement.Ids) res[u64, std.allocator.Error]
```

the narrowings of `all` that `active` marks by their index, over `s`, which holds every extension of `ids`, less each
one that would take one of them away, as a widening of `ids` lifts them, or why the allocator could not say

### init

```mach
pub fun init(a: *std.allocator.Allocator, base: *masc.core.state.Context, all: masc.core.source.Directives, active: u64) res[*Narrowed, masc.core.state.Error]
```

the context `base` narrowed by each narrowing directive of `all` that `active` marks by its index, which `dnit`
gives back

### from

```mach
pub fun from(a: *std.allocator.Allocator, file: *masc.core.register.File, selection: *masc.core.extension.Selection, at: *masc.core.state.Context, values: masc.core.state.Settings, all: masc.core.source.Directives, active: u64) res[*Narrowed, masc.core.state.Error]
```

the view of `file` under `selection` at state `values` over the axes and stream of `at`, but for the values the
selection's spelling states, narrowed by each narrowing directive of `all` that `active` marks by its index, as a
selection a source restates is narrowed, which `dnit` gives back

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, n: *Narrowed)
```

everything `n` holds given back

