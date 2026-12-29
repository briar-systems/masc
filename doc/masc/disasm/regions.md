[masc](../README.md) / [disasm](README.md) / **regions**

# masc.disasm.regions

the data regions of an object, stated as the directives that begin and end them

Source: [`src/disasm/regions.mach`](../../../src/disasm/regions.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`stated`](#stated) | the regions of object `o` the text of the dialect `d` states, appended to `out` in place order |
| [`find`](#find) | the regions the text states found, each marked as data in a section that holds code, and what follows it as code |
| [`written_at`](#written_at) | the directive that ends the region of section `section` that ends at `at`, or with `begins` the one that begins the region that starts there |
| [`next`](#next) | the nearest start or end of a region of section `section` past `at`, `none` for none before it |

---

## Functions

### stated

```mach
pub fun stated(d: *masc.format.dialect.Dialect, o: *mink.model.object.Object, out: *std.collections.vector.Vector[Region]) bool
```

the regions of object `o` the text of the dialect `d` states, appended to `out` in place order. of two that overlap,
which no pair of directives states, the first is stated

| Parameter | |
| :--- | :--- |
| `d` | the dialect |
| `o` | the object |
| `out` | the empty list they are appended to |
| **returns** | whether memory held them |

### find

```mach
pub fun find(d: *Disasm) err[mink.base.fail.Fail]
```

the regions the text states found, each marked as data in a section that holds code, and what follows it as code

### written_at

```mach
pub fun written_at(d: *Disasm, section: u32, at: u64, begins: bool)
```

the directive that ends the region of section `section` that ends at `at`, or with `begins` the one that begins the
region that starts there

### next

```mach
pub fun next(d: *Disasm, section: u32, at: u64, none: u64) u64
```

the nearest start or end of a region of section `section` past `at`, `none` for none before it

