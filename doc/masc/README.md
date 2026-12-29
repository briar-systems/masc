# masc

Version 0.10.11.

| Artifact | Kind | Entry |
| :--- | :--- | :--- |
| `libmasc` | `static` | [`masc.lib.masc`](lib/masc.md) |
| `masc` | `bin` | [`masc.bin.masc`](bin/masc.md) |

| Directory | |
| :--- | :--- |
| [`asm/`](asm/README.md) | assembling source text into objects through the builder |
| [`bin/`](bin/README.md) |  |
| [`build/`](build/README.md) | the instruction-level builder: encodes into sections of a mink object, with labels, relaxation, relocations and its statement record |
| [`cli/`](cli/README.md) |  |
| [`codec/`](codec/README.md) | the encode and decode walks over a row's fields, and decode dispatch |
| [`core/`](core/README.md) |  |
| [`disasm/`](disasm/README.md) | disassembling mink's neutral object back into text that assembles to the same bytes |
| [`emit/`](emit/README.md) | the instruction-level api: code emitted one instruction at a time by row and operands |
| [`format/`](format/README.md) |  |
| [`isa/`](isa/README.md) | the registration of instruction sets, one module per set beside this one |
| [`lib/`](lib/README.md) |  |
| [`syntax/`](syntax/README.md) |  |
| [`tool/`](tool/README.md) |  |
| [`walk/`](walk/README.md) | walks over encoded code driven by instruction effects, such as the constant-time check |

| Module | |
| :--- | :--- |
| [`asm`](asm.md) | assembling source text into objects through the builder |
| [`build`](build.md) | the instruction-level builder: encodes into sections of a mink object, with labels, relaxation, relocations and its statement record |
| [`codec`](codec.md) | the encode and decode walks over a row's fields, and decode dispatch |
| [`disasm`](disasm.md) | disassembling mink's neutral object back into text that assembles to the same bytes |
| [`emit`](emit.md) | the instruction-level api: code emitted one instruction at a time by row and operands |
| [`inline`](inline.md) | inline assembly for mach: parsing and effects at sema time, encoding after register allocation |
| [`isa`](isa.md) | the registration of instruction sets, one module per set beside this one |
| [`walk`](walk.md) | walks over encoded code driven by instruction effects, such as the constant-time check |

Depends on `std`, `mink`, `yaml`, `deflate`, `zstd`.
