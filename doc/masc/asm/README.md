[masc](../README.md) / **asm**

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

The directory's root module is [`masc.asm`](../asm.md).

| Module | |
| :--- | :--- |
| [`cfi`](cfi.md) | the call frame directives, a layer of rows over the calls of `masc.emit.cfi` |
| [`core`](core.md) | the core directives, as rows of the source model's directive table |
| [`line`](line.md) | the line directives, a layer of rows over the calls of `masc.emit.line` |
| [`model`](model.md) | the assembly source model: statements read into a builder through a table of directives |
| [`seh`](seh.md) | the windows unwind directives, a layer of rows over the frame facts of `masc.emit.seh` |
| [`source`](source.md) | the statement model of assembly source: tokens, statements and the feeds that hand them on |
| [`statement`](statement.md) | the statements the listing and the disassembler both write |

