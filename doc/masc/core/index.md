[masc](../README.md) / [core](README.md) / **index**

# masc.core.index

the sorted indexes every table that is looked up by name or number shares

a table of rows keeps its rows in their own order, which a saved text must
never depend on, and answers "which row is named x" through an index of
entries sorted by key. a table looked up by a number answers through the
numeric form of the same index, entries sorted by an unsigned key. the index is static and generated or written beside
its rows, sorted, complete and in agreement with them, and is trusted as the
rows are, so a lookup is a binary search over it. a key is any byte string, ordered bytewise, so the
spellings of any source (riscv-opcodes record names, x86 iforms, arm
encoding ids, spir-v and wasm opcode names) fit. a key is non-empty except
in an enumeration's member index, where the empty key names the one member
that text naming no other member reads as, and sorts first.

Source: [`src/core/index.mach`](../../../src/core/index.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Entry`](#entry) | `rec` | one key and the row it names |
| [`Index`](#index) | `rec` | entries as a pointer to static entries and a count, ascending by key |
| [`Number`](#number) | `rec` | one numeric key and the row it names, for a table looked up by a number such as a debug register number |
| [`Numbers`](#numbers) | `rec` | numeric entries as a pointer to static entries and a count, ascending by key |

| Functions | |
| :--- | :--- |
| [`find_number`](#find_number) | the row of `index` keyed `key`, by binary search |
| [`lower`](#lower) | `c` in lower case when it is an ascii capital |
| [`compare`](#compare) | how the key `key` orders against the bytes of `with`, bytewise and with ascii capitals of `with` read as lower case when `fold` |
| [`find_view`](#find_view) | the row of `index` keyed by the bytes of `key`, by binary search |
| [`lower_bound`](#lower_bound) | the first entry of `index` whose key orders at or after the bytes of `key`, read as `find_view` reads them, `index.len` when none does |
| [`begins`](#begins) | whether the key `key` begins with the bytes of `with`, read as `compare` reads them |
| [`find`](#find) | the row of `index` keyed `key`, by binary search |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_ENTRIES` | `Index` | `Index{...}` | the index of a table with no rows |
| `NO_NUMBERS` | `Numbers` | `Numbers{...}` | the numeric index of a table with no rows |

## Types

### Entry

```mach
pub rec Entry {
    key: str;
    row: u32;
}
```

one key and the row it names

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the key, as its row states it |
| `row` | `u32` | the row's index in its table |

### Index

```mach
pub rec Index {
    at:  *Entry;
    len: u32;
}
```

entries as a pointer to static entries and a count, ascending by key

### Number

```mach
pub rec Number {
    key: u64;
    row: u32;
}
```

one numeric key and the row it names, for a table looked up by a number such as a debug register number

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u64` | the key, as its row states it |
| `row` | `u32` | the row's index in its table |

### Numbers

```mach
pub rec Numbers {
    at:  *Number;
    len: u32;
}
```

numeric entries as a pointer to static entries and a count, ascending by key

## Functions

### find_number

```mach
pub fun find_number(index: *Numbers, key: u64) opt[u32]
```

the row of `index` keyed `key`, by binary search

### lower

```mach
pub fun lower(c: u8) u8
```

`c` in lower case when it is an ascii capital

### compare

```mach
pub fun compare(key: str, with: View, fold: bool) i64
```

how the key `key` orders against the bytes of `with`, bytewise and with ascii capitals of `with` read as lower case when `fold`

### find_view

```mach
pub fun find_view(index: *Index, key: View, fold: bool) opt[u32]
```

the row of `index` keyed by the bytes of `key`, by binary search. a `fold` reads the capitals of `key` as lower case, which finds
the row only of a key that is itself lower case

### lower_bound

```mach
pub fun lower_bound(index: *Index, key: View, fold: bool) u32
```

the first entry of `index` whose key orders at or after the bytes of `key`, read as `find_view` reads them, `index.len` when none does

### begins

```mach
pub fun begins(key: str, with: View, fold: bool) bool
```

whether the key `key` begins with the bytes of `with`, read as `compare` reads them

### find

```mach
pub fun find(index: *Index, key: str) opt[u32]
```

the row of `index` keyed `key`, by binary search

