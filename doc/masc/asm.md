[masc](README.md) / **asm**

# masc.asm

assembling source text into objects through the builder

the file-level assembler: a .s file read through the source model of
`masc.asm.model` with the core directives of `masc.asm.core`, the set's
integer data directives, and any layers the caller adds, into mink's
neutral object in memory.

a dialect whose text states the one module its format builds
(`dialect.Dialect.module`) is read as the disassembler writes it. a module
that is one instruction stream (`stream.Module.stream`), as spir-v's, is
the builder's one section of that stream, so it is assembled as any other
source. a module with text of its own (`stream.Module.printed`), as wasm's
fields, is read whole by its set's reader into the neutral object of the
module, which the format writes as every other object.

Source: [`src/asm.mach`](../../src/asm.mach)

Uses types from [`masc.asm.model`](asm/model.md), [`masc.core.diagnostic`](core/diagnostic.md), [`masc.core.set`](core/set.md), [`masc.core.state`](core/state.md), [`masc.format.dialect`](format/dialect.md).

| Functions | |
| :--- | :--- |
| [`init`](#init) | an assembler over `s` with the core directives, the set's integer data directives and `options.layers`, its current section `.text`, writing under the object's context `object`, which the caller makes with `set.make` for `options.arch` and keeps until the assembler is released |
| [`assemble`](#assemble) | the `len` bytes of `text`, whose first byte is at `origin`, assembled under the object's context `object` into mink's neutral object, which the caller releases |
| [`read`](#read) | the `len` bytes of `text`, whose first byte is at `origin`, read by the assembler `m` over `s` into its builder, which the caller finishes, so a caller that reads the builder's record after the object is made, as a listing does, keeps it |
| [`assembled`](#assembled) | the `len` bytes of `text`, whose first byte is at `origin`, assembled under the object's context `object` into mink's neutral object as the dialect `options.dialect` states an object: the module of a dialect whose text prints one, read whole by its reader (`printed`), and every other text through the builder (`assemble`), which the caller releases |
| [`whole`](#whole) | whether the text of the dialect `d` states its module whole, which `assembled` reads by its set's reader with no builder, in one step no builder lays out, encodes or lists |

---

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, s: *masc.core.set.Set, object: *masc.core.state.Context, options: masc.asm.model.Options) res[masc.asm.model.Assembler, masc.asm.model.Refusal]
```

an assembler over `s` with the core directives, the set's integer data directives and `options.layers`, its
current section `.text`, writing under the object's context `object`, which the caller makes with `set.make` for
`options.arch` and keeps until the assembler is released

### assemble

```mach
pub fun assemble(a: *std.allocator.Allocator, s: *masc.core.set.Set, object: *masc.core.state.Context, options: masc.asm.model.Options, text: *u8, len: usize, origin: masc.core.diagnostic.Position) res[mink.model.object.Object, masc.asm.model.Refusal]
```

the `len` bytes of `text`, whose first byte is at `origin`, assembled under the object's context `object` into mink's
neutral object, which the caller releases

### read

```mach
pub fun read(m: *masc.asm.model.Assembler, s: *masc.core.set.Set, text: *u8, len: usize, origin: masc.core.diagnostic.Position) err[masc.asm.model.Refusal]
```

the `len` bytes of `text`, whose first byte is at `origin`, read by the assembler `m` over `s` into its builder, which
the caller finishes, so a caller that reads the builder's record after the object is made, as a listing does, keeps it

### assembled

```mach
pub fun assembled(a: *std.allocator.Allocator, s: *masc.core.set.Set, object: *masc.core.state.Context, options: masc.asm.model.Options, text: *u8, len: usize, origin: masc.core.diagnostic.Position) res[mink.model.object.Object, masc.asm.model.Refusal]
```

the `len` bytes of `text`, whose first byte is at `origin`, assembled under the object's context `object` into mink's
neutral object as the dialect `options.dialect` states an object: the module of a dialect whose text prints one, read
whole by its reader (`printed`), and every other text through the builder (`assemble`), which the caller releases

### whole

```mach
pub fun whole(d: *masc.format.dialect.Dialect) bool
```

whether the text of the dialect `d` states its module whole, which `assembled` reads by its set's reader with no
builder, in one step no builder lays out, encodes or lists

