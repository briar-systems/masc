[masc](../README.md) / [cli](README.md) / **assembly**

# masc.cli.assembly

the work assemble, inline and listing share as stages of the run's log: a source read and parsed,
its builder's layout and encoding, and the object written with the `assembled` result

the parse stage runs from reading the file to the assembler's finish, less the time the builder
measured laying out and encoding, which close as the layout and encode stages after it. a
refusal of the finish is counted on encode where encoding began, and on layout before.

Source: [`src/cli/assembly.mach`](../../../src/cli/assembly.mach)

Uses types from [`masc.asm.cfi`](../asm/cfi.md), [`masc.asm.line`](../asm/line.md), [`masc.asm.model`](../asm/model.md), [`masc.asm.seh`](../asm/seh.md), [`masc.build.stats`](../build/stats.md), [`masc.cli.context`](context.md), [`masc.tool.render`](../tool/render.md).

| Type | | |
| :--- | :--- | :--- |
| [`Assembly`](#assembly) | `rec` | an assembly under way, which stays where it is from `init` to `dnit`, its layers pointing into it |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an assembly made in `a` with the line, call frame and windows unwind directives layered over it, nothing read yet |
| [`dnit`](#dnit) | everything the assembly holds given back, after the assembler its layers serve |
| [`layers`](#layers) | the layers over the assembly, as an assembler takes them |
| [`load`](#load) | the file at `path` read whole into the assembly as its parse stage begins, the stage closed on a refusal |
| [`unparsed`](#unparsed) | the parse stage closed on the refusals rendered within it |
| [`printed`](#printed) | the source assembled by the target's set into the module the dialect's text states whole, in one step as the parse stage, which closes then, into `out` |
| [`begun`](#begun) | an assembler over the target's set and the layers `l` made into `m`, its builder measured, as the parse stage goes on, the stage closed on a refusal |
| [`read`](#read) | the source read by `m` over the target's set into its builder as the parse stage goes on, the stage closed on a refusal |
| [`finish`](#finish) | the assembler `m`, its source read, finished into its builder's object, which `m` keeps: the parse stage closed, then the layout and encode stages as the builder measured them, a refusal counted on the stage it came in |
| [`taken`](#taken) | the object `m`'s builder finished, handed over into `out`, a refusal rendered |
| [`written`](#written) | the object `file` written as a file of the target's format at `out` as the write stage, which it releases, and the `assembled` result: the target, the object's sections, symbols and relocations, the warnings, the time and the output |

---

## Types

### Assembly

```mach
pub rec Assembly {
    lines:  masc.asm.line.Context;
    over:   masc.asm.model.Layer;
    frames: masc.asm.cfi.Text;
    framed: masc.asm.model.Layer;
    codes:  masc.asm.seh.Text;
    coded:  masc.asm.model.Layer;
    layers: [3]*masc.asm.model.Layer;
    stats:  masc.build.stats.Stats;
    parse:  masc.cli.context.Stage;
    source: std.collections.vector.Vector[u8];
    loaded: bool;
}
```

an assembly under way, which stays where it is from `init` to `dnit`, its layers pointing into it

| Field | Type | |
| :--- | :--- | :--- |
| `lines` | `masc.asm.line.Context` | the line directives' state, `over` its layer |
| `frames` | `masc.asm.cfi.Text` | the call frame directives' state, `framed` its layer |
| `codes` | `masc.asm.seh.Text` | the windows unwind directives' state, `coded` its layer |
| `layers` | `[3]*masc.asm.model.Layer` | the three layers over the assembly, in the order they are read |
| `stats` | `masc.build.stats.Stats` | what the builder measured of laying out and encoding |
| `parse` | `masc.cli.context.Stage` | the parse stage, begun as the source is read |
| `source` | `std.collections.vector.Vector[u8]` | the source's bytes, once `loaded` |

## Functions

### init

```mach
pub fun init(r: *Run, a: *Assembly)
```

an assembly made in `a` with the line, call frame and windows unwind directives layered over it, nothing read yet

### dnit

```mach
pub fun dnit(a: *Assembly)
```

everything the assembly holds given back, after the assembler its layers serve

### layers

```mach
pub fun layers(a: *Assembly) masc.asm.model.Layers
```

the layers over the assembly, as an assembler takes them

### load

```mach
pub fun load(r: *Run, a: *Assembly, path: str) masc.tool.render.Exit
```

the file at `path` read whole into the assembly as its parse stage begins, the stage closed on a refusal

### unparsed

```mach
pub fun unparsed(r: *Run, a: *Assembly)
```

the parse stage closed on the refusals rendered within it

### printed

```mach
pub fun printed(r: *Run, a: *Assembly, o: *masc.cli.context.Output, formats: *mink.format.registry.Registry, path: str, out: *mink.model.object.Object) masc.tool.render.Exit
```

the source assembled by the target's set into the module the dialect's text states whole, in one step as the parse
stage, which closes then, into `out`

### begun

```mach
pub fun begun(r: *Run, a: *Assembly, o: *masc.cli.context.Output, formats: *mink.format.registry.Registry, path: str, l: masc.asm.model.Layers, m: *masc.asm.model.Assembler) masc.tool.render.Exit
```

an assembler over the target's set and the layers `l` made into `m`, its builder measured, as the parse stage goes on,
the stage closed on a refusal

### read

```mach
pub fun read(r: *Run, a: *Assembly, o: *masc.cli.context.Output, m: *masc.asm.model.Assembler, path: str) masc.tool.render.Exit
```

the source read by `m` over the target's set into its builder as the parse stage goes on, the stage closed on a
refusal

### finish

```mach
pub fun finish(r: *Run, a: *Assembly, m: *masc.asm.model.Assembler, path: str) res[*mink.model.object.Object, masc.tool.render.Exit]
```

the assembler `m`, its source read, finished into its builder's object, which `m` keeps: the parse stage closed, then
the layout and encode stages as the builder measured them, a refusal counted on the stage it came in

### taken

```mach
pub fun taken(r: *Run, a: *Assembly, m: *masc.asm.model.Assembler, path: str, out: *mink.model.object.Object) masc.tool.render.Exit
```

the object `m`'s builder finished, handed over into `out`, a refusal rendered

### written

```mach
pub fun written(r: *Run, formats: *mink.format.registry.Registry, o: *masc.cli.context.Output, file: *mink.model.object.Object, out: str) masc.tool.render.Exit
```

the object `file` written as a file of the target's format at `out` as the write stage, which it releases, and the
`assembled` result: the target, the object's sections, symbols and relocations, the warnings, the time and the output

