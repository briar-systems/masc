[masc](../README.md) / [walk](README.md) / **streaming**

# masc.walk.streaming

Source: [`src/walk/streaming.mach`](../../../src/walk/streaming.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.effect`](../core/effect.md), [`masc.core.footprint`](../core/footprint.md), [`masc.core.operand`](../core/operand.md).

| Functions | |
| :--- | :--- |
| [`pushed_again`](#pushed_again) | whether type `ref` of a signature is one it pushes again, of `sig`'s pushes |
| [`pop_count`](#pop_count) | how many values the shape `s` of an instruction of signature `sig` pops |
| [`entry_key`](#entry_key) | the key of the entry operand `op` of `ins` names, none for an operand holding no id |
| [`entries_read`](#entries_read) | whether an entry `ins` reads through its operands may hold a secret under `p` |
| [`carry`](#carry) | the values of the pop of `sig` of type `ref` copied into `w.carried`, the deepest first, from the pops of shape `s` on top of `p`'s stack, none when the instruction pops no value of that type |
| [`apply_stream`](#apply_stream) | what an instruction of a typed stream leaves secret, applied to `p`: the entries it writes take `value`, and its pops are replaced on the stack, by the params an opening instruction passes into its block as they are, else by its pushes, each a value a jump pops of the same type and count as it pushes, as br_if leaves the values its label takes, or the first of those it pops where it pushes them less the last, as br_on_non_null, kept as it was, and every other taking `value` |
| [`names_depth`](#names_depth) | whether `positions` names the value at `depth`, the last bit standing for every value past it |

---

## Functions

### pushed_again

```mach
pub fun pushed_again(sig: *masc.core.effect.Signature, ref: masc.core.effect.TypeRef) bool
```

whether type `ref` of a signature is one it pushes again, of `sig`'s pushes

### pop_count

```mach
pub fun pop_count(w: *Walk, s: *Shape, sig: *masc.core.effect.Signature) usize
```

how many values the shape `s` of an instruction of signature `sig` pops

### entry_key

```mach
pub fun entry_key(ins: *masc.codec.Decoded, op: u8) opt[u64]
```

the key of the entry operand `op` of `ins` names, none for an operand holding no id

### entries_read

```mach
pub fun entries_read(p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint) bool
```

whether an entry `ins` reads through its operands may hold a secret under `p`. an operand holding no id may name
any entry

### carry

```mach
pub fun carry(w: *Walk, p: *Point, s: *Shape, sig: *masc.core.effect.Signature, ref: masc.core.effect.TypeRef) err[std.allocator.Error]
```

the values of the pop of `sig` of type `ref` copied into `w.carried`, the deepest first, from the pops of shape `s`
on top of `p`'s stack, none when the instruction pops no value of that type

### apply_stream

```mach
pub fun apply_stream(w: *Walk, p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint, s: *Shape, value: bool, model: *Call, followed: bool) err[std.allocator.Error]
```

what an instruction of a typed stream leaves secret, applied to `p`: the entries it writes take `value`, and its pops
are replaced on the stack, by the params an opening instruction passes into its block as they are, else by its
pushes, each a value a jump pops of the same type and count as it pushes, as br_if leaves the values its label
takes, or the first of those it pops where it pushes them less the last, as br_on_non_null, kept as it was, and every
other taking `value`. a call, whose callee the walk does not read, leaves what it
pushes, every entry and every address secret when anything is, unless `model` states its callee, when `value` is its
join: what it pushes takes that, or holds no secret where `followed` says its results follow arguments holding none,
and `modeled` has left the memory

### names_depth

```mach
pub fun names_depth(positions: masc.core.operand.Positions, depth: usize) bool
```

whether `positions` names the value at `depth`, the last bit standing for every value past it

