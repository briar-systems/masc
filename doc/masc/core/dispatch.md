[masc](../README.md) / [core](README.md) / **dispatch**

# masc.core.dispatch

a set's codec record and its decode dispatch, the shape every set's walks read

a codec names a set's field table, register file, rows and decode dispatch.
decode finds its row through a static dispatch: a tree of nodes, each
reading one set-supplied key from the stream and searching its sorted
entries for a child node or a short list of candidate rows.

Source: [`src/core/dispatch.mach`](../../../src/core/dispatch.mach)

Uses types from [`masc.core.field`](field.md), [`masc.core.form`](form.md), [`masc.core.index`](index.md), [`masc.core.register`](register.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md), [`masc.core.stream`](stream.md).

| Type | | |
| :--- | :--- | :--- |
| [`Key`](#key) | `rec` | a set-supplied dispatch key: a value read from the instruction at the offset given under the context decoded in, without consuming it, as x86's 0x40 to 0x4f are inc and dec at width 32 and rex prefixes at 64 |
| [`Node`](#node) | `rec` | a node of a dispatch tree |
| [`Entry`](#entry) | `rec` | one key value of a node |
| [`Dispatch`](#dispatch) | `rec` | a set's decode dispatch, its root at node 0 |
| [`Codec`](#codec) | `rec` | what a set's walks read |

---

## Types

### Key

```mach
pub rec Key {
    name:    str;
    extract: fun(*masc.core.state.Context, *masc.core.field.Stream, usize) res[u64, masc.core.field.Refusal];
}
```

a set-supplied dispatch key: a value read from the instruction at the offset given under the context decoded in,
without consuming it, as x86's 0x40 to 0x4f are inc and dec at width 32 and rex prefixes at 64

### Node

```mach
pub rec Node {
    key:   u16;
    first: u32;
    count: u32;
}
```

a node of a dispatch tree

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u16` | the key it reads |
| `first` | `u32` | its first entry |
| `count` | `u32` | how many entries it has, sorted by value |

### Entry

```mach
pub rec Entry {
    value: u64;
    node:  u32;
    first: u32;
    count: u32;
}
```

one key value of a node

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u64` | the key value |
| `node` | `u32` | the child node's index plus one, or 0 for a leaf |
| `first` | `u32` | a leaf's first candidate |
| `count` | `u32` | how many candidates a leaf has, tried in preference order |

### Dispatch

```mach
pub rec Dispatch {
    keys:            *Key;
    key_count:       u32;
    nodes:           *Node;
    node_count:      u32;
    entries:         *Entry;
    entry_count:     u32;
    candidates:      *u32;
    candidate_count: u32;
}
```

a set's decode dispatch, its root at node 0

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `*Key` | the keys nodes read |
| `key_count` | `u32` | how many keys there are |
| `nodes` | `*Node` | the nodes |
| `node_count` | `u32` | how many nodes there are |
| `entries` | `*Entry` | every node's entries |
| `entry_count` | `u32` | how many entries there are |
| `candidates` | `*u32` | indices of the codec's rows the leaves name |
| `candidate_count` | `u32` | how many candidates there are |

### Codec

```mach
pub rec Codec {
    fields:    *masc.core.field.Table;
    registers: *masc.core.register.File;
    rows:      masc.core.row.Rows;
    keys:      masc.core.index.Index;
    dispatch:  *Dispatch;
    element:   u8;
    forms:     masc.core.form.FormFields;
    stream:    *masc.core.stream.Hooks;
}
```

what a set's walks read

| Field | Type | |
| :--- | :--- | :--- |
| `fields` | `*masc.core.field.Table` | the field table |
| `registers` | `*masc.core.register.File` | the register file operands name registers of, nil for a set with none, as spir-v and wasm |
| `rows` | `masc.core.row.Rows` | the set's rows |
| `keys` | `masc.core.index.Index` | the rows by key, one entry per row |
| `dispatch` | `*Dispatch` | the decode dispatch over the rows |
| `element` | `u8` | the quantity of the register file that is the narrowest element width the set's vector state may set, by its index plus one, which the walks decide the element width rules at, as risc-v's sew_min. 0 for none |
| `forms` | `masc.core.form.FormFields` | the choices of the form fields its kinds read and write, each with the marker the syntax spells it by |
| `stream` | `*masc.core.stream.Hooks` | how a typed stream keeps its state across instructions, which its readers reach through the context's stream, nil for a machine set, whose instructions read alone |

