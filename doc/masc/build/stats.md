[masc](../README.md) / [build](README.md) / **stats**

# masc.build.stats

what a builder measures of its work when the caller asks

a caller owns a `Stats`, zeroed, and hands it to `measure`. the builder then reads the monotonic clock around each stage
and adds the time to that stage's field. a builder never handed one reads no clock. a stage's timer is one field here and one `begin` and `lap` pair around the stage

Source: [`src/build/stats.mach`](../../../src/build/stats.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Stats`](#stats) | `rec` | the measures of a builder |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | the clock read to start timing a stage, none when no stats are asked for or the clock refused |
| [`lap`](#lap) | adds the time since `from` to the stage field `into`, as nothing when the stage was not started |

---

## Types

### Stats

```mach
pub rec Stats {
    layout: u64;
    encode: u64;
}
```

the measures of a builder

| Field | Type | |
| :--- | :--- | :--- |
| `layout` | `u64` | nanoseconds spent laying out, summed over every layout the builder made. it holds the encoding too, as the pass that settles writes every section's bytes and relocations |
| `encode` | `u64` | nanoseconds spent making the object from the encoding the layout kept, summed over every finish |

## Functions

### begin

```mach
pub fun begin(s: *Stats) opt[std.chrono.time.Instant]
```

the clock read to start timing a stage, none when no stats are asked for or the clock refused

### lap

```mach
pub fun lap(from: opt[std.chrono.time.Instant], into: *u64)
```

adds the time since `from` to the stage field `into`, as nothing when the stage was not started

