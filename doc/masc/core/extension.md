[masc](../README.md) / [core](README.md) / **extension**

# masc.core.extension

the extension catalog of an instruction set and the selections closed over it

a catalog is a static literal of extension rows and level rows. a selection
names extensions and levels, closes them over their implications once, and
holds the closed set sized from its catalog. a spelling may also state
values of the set's state axes, as risc-v's `rv64` states xlen, which the
selection keeps as the atoms it states beside its members, and a level's
members may be such atoms. the catalog knows no axis: an atom past its rows
is a state value, which `masc.core.state` reads against the set's axes, and
`state.admits` is the one predicate over both.

Source: [`src/core/extension.mach`](../../../src/core/extension.mach)

Uses types from [`masc.core.diagnostic`](diagnostic.md), [`masc.core.requirement`](requirement.md).

| Type | | |
| :--- | :--- | :--- |
| [`Extension`](#extension) | `rec` | one extension of an instruction set |
| [`LevelKind`](#levelkind) | `def` | what a level names: an architecture version, as armv9.2-a and rv64gc, a profile, as rva23u64, or a psabi's level, as x86-64-v3 |
| [`LevelKinds`](#levelkinds) | `def` | kinds of level, a bit each by `kind_bit`, as a directive that restates the selection takes a spelling naming a level of one of them |
| [`Level`](#level) | `rec` | a published group of extensions under one name, such as x86-64-v3 or rv64gc |
| [`NameEntry`](#nameentry) | `rec` | one key of the name index and the rows it names, as aarch64's sha2 names both of aarch64's FEAT_SHA256 and FEAT_SHA1 |
| [`Names`](#names) | `rec` | the name index of a catalog, in ascending order of key, no key given twice |
| [`Conflict`](#conflict) | `rec` | two extensions no selection may hold together, in either order, such as riscv's zcmp and zcd, which share encodings |
| [`Combination`](#combination) | `rec` | a conditional implication: `by` implies `implies` while every extension of `when` is held |
| [`Error`](#error) | `tag` | why a selection was not made |
| [`Syntax`](#syntax) | `rec` | how a set's selections are spelled: the set's names may carry a selection, as riscv's rv64imac_zba does, and `LIST` serves a set whose names do not |
| [`Catalog`](#catalog) | `rec` | an instruction set's extensions and levels, and how its selections are spelled |
| [`Stated`](#stated) | `rec` | the state atoms a spelling states, by value |
| [`Request`](#request) | `rec` | the extensions a spelling names, edited in order and closed after each edit, so a disable removes what an enable before it brought, as `+avx2,-avx` leaves sse4.2 where `-avx,+avx2` leaves avx2 |
| [`Selection`](#selection) | `rec` | a closed selection: every member's implications are members |
| [`Edit`](#edit) | `tag` | one edit of a request, applied in order |
| [`Added`](#added) | `tag` | why a selection with names added over its spelling was not made |

| Functions | |
| :--- | :--- |
| [`kind_bit`](#kind_bit) | the bit of kind `k` |
| [`refusal`](#refusal) | a refusal of the token at `r.spelling[at..at + len]` |
| [`entry`](#entry) | the entry of `catalog`'s name index keyed `key`, by binary search |
| [`only`](#only) | the one extension the entry `e` stands for alone, as a requirement names it: its one row, or of several, the first that is or implies every other through the plain implications, as aarch64's aes names FEAT_AES and FEAT_PMULL and stands for FEAT_PMULL, which implies FEAT_AES |
| [`extensions_of`](#extensions_of) | the extensions the entry `e` enables or removes as an edit: every row it names, as aarch64's `+noaes` removes both FEAT_AES and FEAT_PMULL |
| [`only_level`](#only_level) | the one level the entry `e` names, none when it names an extension or several rows |
| [`lookup`](#lookup) | the extension `catalog` names alone at `spelling[at..at + len]`, by its own name or an alias, as `only` reads it |
| [`request`](#request-1) | an empty request over `catalog` for `spelling`, which starts at `origin` in its source |
| [`request_edit`](#request_edit) | the edit `e` applied to the request, which it leaves closed over the catalog's implications and combinations |
| [`request_add`](#request_add) | the atom `id` enabled: an extension of the catalog with what it implies, or a state value past its rows stated |
| [`request_name`](#request_name) | every row the name at `r.spelling[at..at + len]` names enabled, its own name or an alias |
| [`request_entry`](#request_entry) | every row the name index's entry `e` names enabled |
| [`request_remove`](#request_remove) | the extension `id` disabled with every extension that needs it, so a name after it brings back only what it implies, as `+v9.2a,-lse` and `armv8.1-a+nolse` read left to right |
| [`request_dnit`](#request_dnit) | release a request that will not be closed |
| [`grow`](#grow) | `members` closed over the implications and combinations of `catalog` to a fixed point, conflicts unchecked |
| [`close`](#close) | the request closed over its implications and combinations to a fixed point |
| [`select`](#select) | the closed selection `spelling` names in the catalog's syntax |
| [`select_adding`](#select_adding) | the closed selection `spelling` names in the catalog's syntax with every row each of `names[0..count]` names enabled over it, by its own name or an alias, as a target adds extensions to its instruction set |
| [`select_of`](#select_of) | the closed selection `spelling` names in the catalog's syntax, each level it names of one of `kinds`, as aarch64's `.arch` names an architecture |
| [`reopen`](#reopen) | a request that starts from the selection `s`, the extensions it names and the state atoms it states, which the caller edits and closes |
| [`added`](#added-1) | the closure of `s` with the atoms `ids` added, the state atoms it states kept stated, in storage of its own, as a widening of the selection in force makes it |
| [`dnit`](#dnit) | release a selection's storage |
| [`copy`](#copy) | a copy of the closed selection `s` in storage of its own, as a narrowing starts from |
| [`within`](#within) | whether every member of `s` is a member of `of`, both of one catalog, the state atoms either states aside |
| [`has`](#has) | whether the closed selection holds the atom `id`: the extension of that row, or the state value its spelling states |
| [`implied_but`](#implied_but) | whether something held other than the extensions of `but` still implies `id`, so removing `but` together would leave the selection open, as removing aarch64's aes takes FEAT_PMULL, which implies FEAT_AES, with it |
| [`without`](#without) | the extension `id` removed from the selection with every member that implies it, directly or through others, so the selection stays closed |
| [`spell`](#spell) | the selection's spelling in its catalog's syntax, appended to `out`, the catalog's base name where the syntax spells it by nothing |
| [`spell_versioned`](#spell_versioned) | the selection's spelling in its catalog's syntax with each member's revision, appended to `out`, the catalog's base name where the syntax spells it by nothing |
| [`base_only`](#base_only) | whether `spelling` is the catalog's base name where no entry of its name index has it, which every syntax reads as the base selection, nothing added |
| [`append`](#append) | `text` appended to `out` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ARCH` | `LevelKind` | `0` |  |
| `PROFILE` | `LevelKind` | `1` |  |
| `PSABI` | `LevelKind` | `2` |  |
| `EVERY_KIND` | `LevelKinds` | `0xff` | every kind of level, and each kind alone |
| `ARCH_KIND` | `LevelKinds` | `1` |  |
| `PROFILE_KIND` | `LevelKinds` | `2` |  |
| `PSABI_KIND` | `LevelKinds` | `4` |  |
| `NO_NAMES` | `Names` | `Names{...}` |  |
| `MAX_STATED` | `u32` | `8` | the most state atoms a spelling states, one per axis of a set with the most axes |
| `MAX_ROWS` | `u32` | `4096` | the most extension rows a catalog holds, which `only` closes a row over without an allocator |
| `OTHER_KIND` | `str` | `"names a level of a kind this does not take"` | why a spelling was refused that names a level of a kind its reader does not take |
| `LIST` | `Syntax` | `Syntax{...}` | the syntax of a set whose names carry no selection: `name,name,...` names carry no revision, so the versioned spelling is the plain one |

## Types

### Extension

```mach
pub rec Extension {
    name:        str;
    implies:     masc.core.requirement.Ids;
    revision:    str;
    target_only: str;
}
```

one extension of an instruction set

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name selections and diagnostics spell |
| `implies` | `masc.core.requirement.Ids` | the extensions selecting this one brings with it |
| `revision` | `str` | the specification revision that ratified it, as the set's sources spell it |
| `target_only` | `str` | why only a whole target's selection may hold it, as risc-v's f picks the calling convention's float registers, nil where one function's code may select it alone |

### LevelKind

```mach
pub def LevelKind: u8
```

what a level names: an architecture version, as armv9.2-a and rv64gc, a profile, as rva23u64, or a psabi's level, as
x86-64-v3

### LevelKinds

```mach
pub def LevelKinds: u8
```

kinds of level, a bit each by `kind_bit`, as a directive that restates the selection takes a spelling naming a level of
one of them

### Level

```mach
pub rec Level {
    name:    str;
    kind:    LevelKind;
    members: masc.core.requirement.Ids;
    state:   masc.core.requirement.Ids;
}
```

a published group of extensions under one name, such as x86-64-v3 or rv64gc

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name selections spell, never also an extension's |
| `kind` | `LevelKind` | what it names |
| `members` | `masc.core.requirement.Ids` | the extensions the level selects, closed with the rest of the selection |
| `state` | `masc.core.requirement.Ids` | the state atoms it sets, as rv64gc sets xlen=64, each past the catalog's rows. never a value of an axis code switches, as x86's width, which the selection's state would hold against the source's directives. gen refuses a level record that sets one |

### NameEntry

```mach
pub rec NameEntry {
    key:       str;
    rows:      masc.core.requirement.Ids;
    canonical: bool;
}
```

one key of the name index and the rows it names, as aarch64's sha2 names both of aarch64's FEAT_SHA256 and FEAT_SHA1.
a selection that spells it enables every row, and a requirement it names is the one row `only` finds

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the name |
| `rows` | `masc.core.requirement.Ids` | the rows it names, each an extension's id, or the extension count plus a level's index |
| `canonical` | `bool` | whether it is its one row's own name, which a selection's spelling and diagnostics use. every row has exactly one canonical key, and an alias names its rows by another |

### Names

```mach
pub rec Names {
    at:  *NameEntry;
    len: u32;
}
```

the name index of a catalog, in ascending order of key, no key given twice

### Conflict

```mach
pub rec Conflict {
    a: masc.core.requirement.Id;
    b: masc.core.requirement.Id;
}
```

two extensions no selection may hold together, in either order, such as
riscv's zcmp and zcd, which share encodings

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `masc.core.requirement.Id` | one extension of the pair |
| `b` | `masc.core.requirement.Id` | the other |

### Combination

```mach
pub rec Combination {
    by:      masc.core.requirement.Id;
    when:    masc.core.requirement.Ids;
    implies: masc.core.requirement.Ids;
}
```

a conditional implication: `by` implies `implies` while every extension of `when` is held

| Field | Type | |
| :--- | :--- | :--- |
| `by` | `masc.core.requirement.Id` | the extension that carries the implication |
| `when` | `masc.core.requirement.Ids` | the conditions, none of them the carrier |
| `implies` | `masc.core.requirement.Ids` | the extensions the selection then holds as well |

### Error

```mach
pub tag Error: u8 {
    refused:  masc.core.diagnostic.Diagnostic;
    conflict: Conflict;
    memory:   std.allocator.Error;
}
```

why a selection was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` | `masc.core.diagnostic.Diagnostic` | the spelling was refused, with one diagnostic at the token refused, its length zero when it is about the spelling as a whole |
| `conflict` | `Conflict` | the closure held a pair of extensions that cannot coexist |
| `memory` | `std.allocator.Error` | the allocator refused the selection's storage |

### Syntax

```mach
pub rec Syntax {
    parse:     fun(*Request) err[Error];
    spell:     fun(*Selection, *std.collections.vector.Vector[u8]) err[std.allocator.Error];
    versioned: fun(*Selection, *std.collections.vector.Vector[u8]) err[std.allocator.Error];
}
```

how a set's selections are spelled: the set's names may carry a selection, as
riscv's rv64imac_zba does, and `LIST` serves a set whose names do not

| Field | Type | |
| :--- | :--- | :--- |
| `parse` | `fun(*Request) err[Error]` | adds the extensions and levels the request's spelling names to it, or one refusal |
| `spell` | `fun(*Selection, *std.collections.vector.Vector[u8]) err[std.allocator.Error]` | appends the closed selection's spelling to the buffer |
| `versioned` | `fun(*Selection, *std.collections.vector.Vector[u8]) err[std.allocator.Error]` | appends the closed selection's spelling with each member's revision, as an object states the selection it was built for, as risc-v's Tag_RISCV_arch. `parse` reads it back to the same selection |

### Catalog

```mach
pub rec Catalog {
    extensions:        *Extension;
    count:             u32;
    levels:            *Level;
    level_count:       u32;
    names:             Names;
    name_keys:         *str;
    conflicts:         *Conflict;
    conflict_count:    u32;
    combinations:      *Combination;
    combination_count: u32;
    syntax:            *Syntax;
    base:              str;
}
```

an instruction set's extensions and levels, and how its selections are spelled

| Field | Type | |
| :--- | :--- | :--- |
| `extensions` | `*Extension` | the extension rows, each one's id its index |
| `count` | `u32` | how many extension rows there are |
| `levels` | `*Level` | the level rows, nil when the set has none |
| `level_count` | `u32` | how many level rows there are |
| `names` | `Names` | the extensions and levels by name, a canonical entry per extension and per level and an alias entry per other name a consumer spells it by |
| `name_keys` | `*str` | the keys of `names` in its order, as one array of `names.len` spellings, which a refusal lists as the names it accepts without building them |
| `conflicts` | `*Conflict` | the pairs no selection may hold together, each stated once, nil when the set has none |
| `conflict_count` | `u32` | how many conflict rows there are |
| `combinations` | `*Combination` | the conditional implications, nil when the set has none |
| `combination_count` | `u32` | how many combination rows there are |
| `syntax` | `*Syntax` | how the set's selections are spelled |
| `base` | `str` | the name of the base selection, the baseline with nothing added, which a selection its syntax spells by nothing is spelled by, so no spelling is empty: a level of no members where the catalog has one, else a name its sources or its vendors' tooling give that set, which no row or other level is named and every syntax reads back to the base selection |

### Stated

```mach
pub rec Stated {
    at:  [MAX_STATED]masc.core.requirement.Id;
    len: u32;
}
```

the state atoms a spelling states, by value

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[MAX_STATED]masc.core.requirement.Id` | the atoms, each past the catalog's rows, the first `len` of them |
| `len` | `u32` | how many there are |

### Request

```mach
pub rec Request {
    catalog:  *Catalog;
    named:    std.collections.bitset.Bitset;
    members:  std.collections.bitset.Bitset;
    stated:   Stated;
    spilled:  bool;
    spelling: str;
    origin:   masc.core.diagnostic.Position;
    kinds:    LevelKinds;
}
```

the extensions a spelling names, edited in order and closed after each edit, so a disable removes what an enable
before it brought, as `+avx2,-avx` leaves sse4.2 where `-avx,+avx2` leaves avx2

| Field | Type | |
| :--- | :--- | :--- |
| `catalog` | `*Catalog` | the catalog the names resolve in |
| `named` | `std.collections.bitset.Bitset` | the extensions held in their own right, one bit per catalog row: those the edits named and what they imply, never what only a combination brings |
| `members` | `std.collections.bitset.Bitset` | `named` closed over the combinations as well |
| `stated` | `Stated` | the state atoms named so far, an atom named again stated once |
| `spilled` | `bool` | whether more state atoms were named than a request holds, which `close` refuses |
| `spelling` | `str` | the spelling being read |
| `origin` | `masc.core.diagnostic.Position` | the position of the spelling's first byte in its source |
| `kinds` | `LevelKinds` | the kinds of the levels its edits enabled |

### Selection

```mach
pub rec Selection {
    catalog: *Catalog;
    named:   std.collections.bitset.Bitset;
    members: std.collections.bitset.Bitset;
    stated:  Stated;
}
```

a closed selection: every member's implications are members

| Field | Type | |
| :--- | :--- | :--- |
| `catalog` | `*Catalog` | the catalog the members are rows of |
| `named` | `std.collections.bitset.Bitset` | the members held in their own right, closed over the plain implications, one bit per catalog row, so an edit that removes an extension keeps them and takes what only a combination brought |
| `members` | `std.collections.bitset.Bitset` | the closed set, `named` and what the combinations bring, one bit per catalog row |
| `stated` | `Stated` | the state atoms its spelling states, which a context starts its axes at over the architecture's initial values |

### Edit

```mach
pub tag Edit: u8 {
    enable:  u32;
    disable: masc.core.requirement.Id;
    state:   masc.core.requirement.Id;
}
```

one edit of a request, applied in order

| Case | Payload | |
| :--- | :--- | :--- |
| `enable` | `u32` | a row of the name index, an extension's id or the extension count plus a level's index, added with what it implies, a level's members and state atoms with it |
| `disable` | `masc.core.requirement.Id` | an extension removed with every member that needs it, as a selection's `without` |
| `state` | `masc.core.requirement.Id` | a state atom stated, past the catalog's rows. two values of one axis are a context's to refuse |

### Added

```mach
pub tag Added: u8 {
    selection: Error;
    name:      u32;
}
```

why a selection with names added over its spelling was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `selection` | `Error` | the spelling's own refusal, a conflict the closure holds, or the allocator's refusal |
| `name` | `u32` | the index among the names added of one the catalog's name index does not hold |

## Functions

### kind_bit

```mach
pub fun kind_bit(k: LevelKind) LevelKinds
```

the bit of kind `k`

### refusal

```mach
pub fun refusal(r: *Request, message: str, at: usize, len: usize) Error
```

a refusal of the token at `r.spelling[at..at + len]`

### entry

```mach
pub fun entry(catalog: *Catalog, key: View, fold: bool) opt[*NameEntry]
```

the entry of `catalog`'s name index keyed `key`, by binary search. a `fold` reads the capitals of `key` as lower case,
which finds only a key that is itself lower case

### only

```mach
pub fun only(catalog: *Catalog, e: *NameEntry) opt[masc.core.requirement.Id]
```

the one extension the entry `e` stands for alone, as a requirement names it: its one row, or of several, the first
that is or implies every other through the plain implications, as aarch64's aes names FEAT_AES and FEAT_PMULL and
stands for FEAT_PMULL, which implies FEAT_AES. none when it names a level, or several rows no one of which implies
the rest, or the catalog holds more than `MAX_ROWS`. an edit that enables or removes the name takes `extensions_of`

### extensions_of

```mach
pub fun extensions_of(catalog: *Catalog, e: *NameEntry) opt[masc.core.requirement.Ids]
```

the extensions the entry `e` enables or removes as an edit: every row it names, as aarch64's `+noaes` removes both
FEAT_AES and FEAT_PMULL. none when it names a level

### only_level

```mach
pub fun only_level(catalog: *Catalog, e: *NameEntry) opt[*Level]
```

the one level the entry `e` names, none when it names an extension or several rows

### lookup

```mach
pub fun lookup(catalog: *Catalog, spelling: str, at: usize, len: usize) opt[masc.core.requirement.Id]
```

the extension `catalog` names alone at `spelling[at..at + len]`, by its own name or an alias, as `only` reads it

### request

```mach
pub fun request(a: *std.allocator.Allocator, catalog: *Catalog, spelling: str, origin: masc.core.diagnostic.Position) res[Request, Error]
```

an empty request over `catalog` for `spelling`, which starts at `origin` in its source

### request_edit

```mach
pub fun request_edit(r: *Request, e: Edit)
```

the edit `e` applied to the request, which it leaves closed over the catalog's implications and combinations

### request_add

```mach
pub fun request_add(r: *Request, id: masc.core.requirement.Id)
```

the atom `id` enabled: an extension of the catalog with what it implies, or a state value past its rows stated

### request_name

```mach
pub fun request_name(r: *Request, at: usize, len: usize) err[Error]
```

every row the name at `r.spelling[at..at + len]` names enabled, its own name or an alias

| Parameter | |
| :--- | :--- |
| **returns** | ok, or a refusal at the name when the catalog has no such name |

### request_entry

```mach
pub fun request_entry(r: *Request, e: *NameEntry)
```

every row the name index's entry `e` names enabled

### request_remove

```mach
pub fun request_remove(r: *Request, id: masc.core.requirement.Id)
```

the extension `id` disabled with every extension that needs it, so a name after it brings back only what it
implies, as `+v9.2a,-lse` and `armv8.1-a+nolse` read left to right

### request_dnit

```mach
pub fun request_dnit(r: *Request) err[std.allocator.Error]
```

release a request that will not be closed

### grow

```mach
pub fun grow(catalog: *Catalog, members: *std.collections.bitset.Bitset, stated: *Stated)
```

`members` closed over the implications and combinations of `catalog` to a fixed point, conflicts unchecked. a
combination's condition may be a state atom, read from `stated`, as risc-v's c brings zcf with f only at xlen=32

### close

```mach
pub fun close(r: Request) res[Selection, Error]
```

the request closed over its implications and combinations to a fixed point. the selection
takes the request's storage, so the request is spent either way

| Parameter | |
| :--- | :--- |
| **returns** | the selection, or a refusal when more state atoms were named than a request holds, or the first conflicting pair the closure holds, with the storage released on either failure |

### select

```mach
pub fun select(a: *std.allocator.Allocator, catalog: *Catalog, spelling: str, origin: masc.core.diagnostic.Position) res[Selection, Error]
```

the closed selection `spelling` names in the catalog's syntax

| Parameter | |
| :--- | :--- |
| `origin` | the position of the spelling's first byte in its source, which its refusal is placed from |
| **returns** | the selection, or the syntax's one refusal, a conflict, or the allocator's refusal |

### select_adding

```mach
pub fun select_adding(a: *std.allocator.Allocator, catalog: *Catalog, spelling: str, names: *str, count: u32) res[Selection, Added]
```

the closed selection `spelling` names in the catalog's syntax with every row each of `names[0..count]` names enabled
over it, by its own name or an alias, as a target adds extensions to its instruction set

### select_of

```mach
pub fun select_of(a: *std.allocator.Allocator, catalog: *Catalog, spelling: str, origin: masc.core.diagnostic.Position, kinds: LevelKinds) res[Selection, Error]
```

the closed selection `spelling` names in the catalog's syntax, each level it names of one of `kinds`, as aarch64's
`.arch` names an architecture

### reopen

```mach
pub fun reopen(a: *std.allocator.Allocator, s: *Selection) res[Request, Error]
```

a request that starts from the selection `s`, the extensions it names and the state atoms it states, which the caller
edits and closes

### added

```mach
pub fun added(a: *std.allocator.Allocator, s: *Selection, ids: masc.core.requirement.Ids) res[Selection, Error]
```

the closure of `s` with the atoms `ids` added, the state atoms it states kept stated, in storage of its own, as a
widening of the selection in force makes it

### dnit

```mach
pub fun dnit(s: *Selection) err[std.allocator.Error]
```

release a selection's storage

### copy

```mach
pub fun copy(a: *std.allocator.Allocator, s: *Selection) res[Selection, std.allocator.Error]
```

a copy of the closed selection `s` in storage of its own, as a narrowing starts from

### within

```mach
pub fun within(s: *Selection, of: *Selection) bool
```

whether every member of `s` is a member of `of`, both of one catalog, the state atoms either states aside

### has

```mach
pub fun has(s: *Selection, id: masc.core.requirement.Id) bool
```

whether the closed selection holds the atom `id`: the extension of that row, or the state value its spelling states

### implied_but

```mach
pub fun implied_but(s: *Selection, id: masc.core.requirement.Id, but: masc.core.requirement.Ids) bool
```

whether something held other than the extensions of `but` still implies `id`, so removing `but` together would leave
the selection open, as removing aarch64's aes takes FEAT_PMULL, which implies FEAT_AES, with it

### without

```mach
pub fun without(s: *Selection, id: masc.core.requirement.Id)
```

the extension `id` removed from the selection with every member that implies
it, directly or through others, so the selection stays closed. a firing
combination that implied it loses its carrier and keeps its conditions. what
the combinations bring is made again from what is left, so a combination that
loses its carrier or a condition takes what it implied, but never a member
that was named

### spell

```mach
pub fun spell(s: *Selection, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the selection's spelling in its catalog's syntax, appended to `out`, the catalog's base name where the syntax spells
it by nothing

### spell_versioned

```mach
pub fun spell_versioned(s: *Selection, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the selection's spelling in its catalog's syntax with each member's revision, appended to `out`, the catalog's base
name where the syntax spells it by nothing

### base_only

```mach
pub fun base_only(catalog: *Catalog, spelling: str) bool
```

whether `spelling` is the catalog's base name where no entry of its name index has it, which every syntax reads as
the base selection, nothing added

### append

```mach
pub fun append(out: *std.collections.vector.Vector[u8], text: str) err[std.allocator.Error]
```

`text` appended to `out`

