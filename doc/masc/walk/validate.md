[masc](../README.md) / [walk](README.md) / **validate**

# masc.walk.validate

the caller's statements indexed by entry and offset, refused where they cannot hold

Source: [`src/walk/validate.mach`](../../../src/walk/validate.mach)

| Functions | |
| :--- | :--- |
| [`index_locals`](#index_locals) | the keys of the entries of the spaces the stream states as a function's own into `w.locals`, as the context's stream holds them, entered into the function |
| [`index_calls`](#index_calls) | the call models indexed by offset into `w.called`, refused at one past the code, as a second at an offset, or by what one names alone |
| [`index_sites`](#index_sites) | the sites indexed by offset into `w.sited`, refused out of ascending order or at one past the code |

---

## Functions

### index_locals

```mach
pub fun index_locals(w: *Walk) err[std.allocator.Error]
```

the keys of the entries of the spaces the stream states as a function's own into `w.locals`, as the context's stream
holds them, entered into the function

### index_calls

```mach
pub fun index_calls(w: *Walk) res[opt[Verdict], std.allocator.Error]
```

the call models indexed by offset into `w.called`, refused at one past the code, as a second at an offset, or by what
one names alone

### index_sites

```mach
pub fun index_sites(w: *Walk) res[opt[Verdict], std.allocator.Error]
```

the sites indexed by offset into `w.sited`, refused out of ascending order or at one past the code

