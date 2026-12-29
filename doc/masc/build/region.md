[masc](../README.md) / [build](README.md) / **region**

# masc.build.region

data regions: the ranges of a section that hold data among its code, each of a kind the format names

`begin` and `end` mark one as the constant-time ranges of `masc.build.frame` are marked, and `record` states each on the
finished object as the fact its dialect names (`masc.format.dialect.Regions`), at the offsets the layout placed its
statements at.

Source: [`src/build/region.mach`](../../../src/build/region.mach)

Uses types from [`masc.format.dialect`](../format/dialect.md).

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | the statements from the cursor of the current section marked as data of the kind `kind`, up to the cursor `end` is called at |
| [`end`](#end) | the region begun last ended at the cursor of the current section, the section it begun in |
| [`closed`](#closed) | refused while a region is left open, which a finish asks before it changes anything |
| [`order`](#order) | the regions put in the order of their sections and starts, as a section's text holds them (`frame.order_frames`) |
| [`count`](#count) | how many data regions the source stated |
| [`at`](#at) | data region `i`, which `count` bounds |
| [`record`](#record) | every region stated on `o`, at the offsets the layout placed its statements at |

---

## Functions

### begin

```mach
pub fun begin(b: *Builder, kind: *masc.format.dialect.Region) err[Refusal]
```

the statements from the cursor of the current section marked as data of the kind `kind`, up to the cursor `end` is
called at

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `kind` | the kind of data |
| **returns** | the refusal of a region inside another, or in a format that keeps none |

### end

```mach
pub fun end(b: *Builder) err[Refusal]
```

the region begun last ended at the cursor of the current section, the section it begun in. one of no statements marks
nothing and is not kept

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| **returns** | the refusal of an end where no region is open, or in another section |

### closed

```mach
pub fun closed(b: *Builder) err[Refusal]
```

refused while a region is left open, which a finish asks before it changes anything

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| **returns** | the refusal of an open region |

### order

```mach
pub fun order(b: *Builder)
```

the regions put in the order of their sections and starts, as a section's text holds them (`frame.order_frames`)

### count

```mach
pub fun count(b: *Builder) usize
```

how many data regions the source stated

### at

```mach
pub fun at(b: *Builder, i: usize) Region
```

data region `i`, which `count` bounds

### record

```mach
pub fun record(b: *Builder, o: *mink.model.object.Object) err[Refusal]
```

every region stated on `o`, at the offsets the layout placed its statements at. one of no bytes marks nothing and is
left out

| Parameter | |
| :--- | :--- |
| `b` | the builder, laid out |
| `o` | its object |
| **returns** | the refusal of a region longer than its format holds |

