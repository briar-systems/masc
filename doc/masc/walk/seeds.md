[masc](../README.md) / [walk](README.md) / **seeds**

# masc.walk.seeds

the statements a caller seeds, checked and held where they apply

Source: [`src/walk/seeds.mach`](../../../src/walk/seeds.mach)

| Functions | |
| :--- | :--- |
| [`seed`](#seed) | the entry state the seeds make, a register's secret in every row overlapping it but one reading zero, a global's off its symbol, the frame seeds indexed by offset into `w.sown` and `w.sowing`, and the access and written seeds into `w.stated`, `w.after` and `w.sowing`, refused naming a register the file has no row of, an entry the stream does not hold, a frame slot, an access or a written place at one past the code, memory or a slot off a symbol, or a global of no symbol |
| [`sow`](#sow) | the frame seeds at `at` held in `p`, the state where the instruction there starts, each slot off its base register's value under it, or off the aligned origin |

---

## Functions

### seed

```mach
pub fun seed(w: *Walk, secrets: *Secrets, p: *Point) res[opt[Verdict], std.allocator.Error]
```

the entry state the seeds make, a register's secret in every row overlapping it but one reading zero, a global's off
its symbol, the frame seeds indexed by offset into `w.sown` and `w.sowing`, and the access and written seeds into
`w.stated`, `w.after` and `w.sowing`, refused naming a register the file has no row of, an entry the stream does not
hold, a frame slot, an access or a written place at one past the code, memory or a slot off a symbol, or a global of no
symbol

### sow

```mach
pub fun sow(w: *Walk, p: *Point, at: usize) err[std.allocator.Error]
```

the frame seeds at `at` held in `p`, the state where the instruction there starts, each slot off its base register's
value under it, or off the aligned origin

