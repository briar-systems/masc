[masc](../README.md) / **disasm**

# masc.disasm

disassembling mink's neutral object back into text that assembles to the same bytes

The directory's root module is [`masc.disasm`](../disasm.md).

| Module | |
| :--- | :--- |
| [`api`](api.md) |  |
| [`branches`](branches.md) | the branches of a disassembly the assembler lays out from their shortest rows, and which of them it grows by itself |
| [`bridges`](bridges.md) |  |
| [`census`](census.md) | what the object's sections are asked about, counted once |
| [`data`](data.md) | the data of a section under disassembly: its data directives, fills and realigned padding |
| [`decode`](decode.md) |  |
| [`defaults`](defaults.md) | the settings an object holds by default, and the facts of it that no text of its sections states |
| [`fixups`](fixups.md) |  |
| [`frames`](frames.md) |  |
| [`hints`](hints.md) | the linker hints of an object, stated as a directive each that names labels before the instructions |
| [`index`](index.md) |  |
| [`locations`](locations.md) |  |
| [`model`](model.md) | the state of one disassembly and the records its parts pass between them |
| [`object`](object.md) |  |
| [`output`](output.md) | the refusals a disassembly answers and the writing of its text |
| [`pairs`](pairs.md) |  |
| [`regions`](regions.md) | the data regions of an object, stated as the directives that begin and end them |
| [`scopes`](scopes.md) | the scopes a disassembly enters and leaves to state what the object's selection does not admit |
| [`sections`](sections.md) | the sections of a disassembly: their names, headers, markers and warnings |
| [`sites`](sites.md) | a function an object file holds, as the constant-time walk reads it |
| [`symbols`](symbols.md) | the symbol declarations of a disassembly, and the link directives it does not state |
| [`verify`](verify.md) | the check that each statement of a disassembly encodes back to the bytes and relocations it was read from |

