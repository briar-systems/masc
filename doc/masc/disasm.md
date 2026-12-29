[masc](README.md) / **disasm**

# masc.disasm

disassembling mink's neutral object back into text that assembles to the same bytes

Source: [`src/disasm.mach`](../../src/disasm.mach)

Uses types from [`masc.core.set`](core/set.md), [`masc.core.state`](core/state.md).

| Functions | |
| :--- | :--- |
| [`read`](#read) | the object file `bytes` holds, read into mink's neutral model through the format of `formats` its magic names, which the caller releases |
| [`file_init`](#file_init) | the object file at `path` loaded through `formats` and read, which `file_dnit` gives back |
| [`file_dnit`](#file_dnit) | everything `f` holds given back, reporting the first refusal |
| [`disassemble`](#disassemble) | the object `o` appended to `out` as assembly text of the set `s` as `options` asks, decoded under the object's context `object`, which the caller makes with `set.make` for the object's architecture: as its sections, or as the module its format builds where the dialect's text states one |

---

## Functions

### read

```mach
pub fun read(formats: *mink.format.registry.Registry, a: *std.allocator.Allocator, bytes: *mink.format.contract.Input) res[mink.model.object.Object, mink.base.fail.Fail]
```

the object file `bytes` holds, read into mink's neutral model through the format of `formats` its magic names, which
the caller releases. the bytes outlive it, as a format may borrow them

### file_init

```mach
pub fun file_init(formats: *mink.format.registry.Registry, a: *std.allocator.Allocator, path: str) res[File, mink.base.fail.Fail]
```

the object file at `path` loaded through `formats` and read, which `file_dnit` gives back

### file_dnit

```mach
pub fun file_dnit(f: *File) err[mink.base.fail.Fail]
```

everything `f` holds given back, reporting the first refusal

### disassemble

```mach
pub fun disassemble(a: *std.allocator.Allocator, s: *masc.core.set.Set, object: *masc.core.state.Context, options: Options, o: *mink.model.object.Object, out: *std.collections.vector.Vector[u8]) err[mink.base.fail.Fail]
```

the object `o` appended to `out` as assembly text of the set `s` as `options` asks, decoded under the object's context
`object`, which the caller makes with `set.make` for the object's architecture: as its sections, or as the module its
format builds where the dialect's text states one

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the disassembler's own indices, given back before it returns |
| **returns** | ok, or the first refusal with `out` as it was |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `ARCH` | `val` | [`masc.disasm.api.ARCH`](disasm/api.md#constants) | why a disassembly is refused, whatever the object states |
| `NO_PARCEL` | `val` | [`masc.disasm.api.NO_PARCEL`](disasm/api.md#constants) |  |
| `NO_BYTE` | `val` | [`masc.disasm.api.NO_BYTE`](disasm/api.md#constants) |  |
| `STREAMED` | `val` | [`masc.disasm.api.STREAMED`](disasm/api.md#constants) |  |
| `DEFINED` | `val` | [`masc.disasm.api.DEFINED`](disasm/api.md#constants) |  |
| `MEMORY` | `val` | [`masc.disasm.api.MEMORY`](disasm/api.md#constants) |  |
| `REREAD` | `val` | [`masc.disasm.api.REREAD`](disasm/api.md#constants) |  |
| `SEQUENCE` | `val` | [`masc.disasm.api.SEQUENCE`](disasm/api.md#constants) | the facts no directive the assembler reads states, each refused for its reason (#181), the source dialect's directives being those `masc.asm.core` reads: - line tables the line directives do not state (`masc.asm.line`): a section's rows run from a sequence's first row to   its section's end, one sequence per section, each row's `.loc` before the instruction or datum it starts at, so   a sequence of another extent, a row at its section's end and a row with an end column are refused - call frame records the call frame directives do not state (`masc.asm.cfi`): a frame begins from the set's starting   rules, names its function by the label placed where it begins and holds only rules a directive states, so other   starting rules, a rule the set's alignment factors do not divide, a scaled or narrow save, a prologue or epilogue   mark, a pointer no label names and overlapping frames are refused - link-order owners written after the sections they order: a link-order section is stated by its `.section` order   flag `o` and a name of the section it orders after, the section's own where its name alone enters it and no symbol   of another section has it, else an anchor the disassembler states at the section's start, which the assembler reads   back to the section only once it is placed |
| `ROW` | `val` | [`masc.disasm.api.ROW`](disasm/api.md#constants) |  |
| `NOTES` | `val` | [`masc.disasm.api.NOTES`](disasm/api.md#constants) |  |
| `ENTRIES` | `val` | [`masc.disasm.api.ENTRIES`](disasm/api.md#constants) |  |
| `LIBRARY` | `val` | [`masc.disasm.api.LIBRARY`](disasm/api.md#constants) |  |
| `GROUPED` | `val` | [`masc.disasm.api.GROUPED`](disasm/api.md#constants) |  |
| `OWNED` | `val` | [`masc.disasm.api.OWNED`](disasm/api.md#constants) |  |
| `EMPTY` | `val` | [`masc.disasm.api.EMPTY`](disasm/api.md#constants) |  |
| `SECTION` | `val` | [`masc.disasm.api.SECTION`](disasm/api.md#constants) |  |
| `KINDLESS` | `val` | [`masc.disasm.api.KINDLESS`](disasm/api.md#constants) |  |
| `UNSIGNED` | `val` | [`masc.disasm.api.UNSIGNED`](disasm/api.md#constants) |  |
| `WARNED` | `val` | [`masc.disasm.api.WARNED`](disasm/api.md#constants) |  |
| `TWICE` | `val` | [`masc.disasm.api.TWICE`](disasm/api.md#constants) |  |
| `NAMELESS` | `val` | [`masc.disasm.api.NAMELESS`](disasm/api.md#constants) |  |
| `QUOTED` | `val` | [`masc.disasm.api.QUOTED`](disasm/api.md#constants) |  |
| `UNSPELLED` | `val` | [`masc.disasm.api.UNSPELLED`](disasm/api.md#constants) |  |
| `INSIGNIFICANT` | `val` | [`masc.disasm.api.INSIGNIFICANT`](disasm/api.md#constants) |  |
| `VERSIONED` | `val` | [`masc.disasm.api.VERSIONED`](disasm/api.md#constants) |  |
| `BINDING` | `val` | [`masc.disasm.api.BINDING`](disasm/api.md#constants) |  |
| `SEARCH` | `val` | [`masc.disasm.api.SEARCH`](disasm/api.md#constants) |  |
| `BRIDGES` | `val` | [`masc.disasm.api.BRIDGES`](disasm/api.md#constants) |  |
| `BRIDGE_ROLE` | `val` | [`masc.disasm.api.BRIDGE_ROLE`](disasm/api.md#constants) |  |
| `BRIDGED` | `val` | [`masc.disasm.api.BRIDGED`](disasm/api.md#constants) |  |
| `NO_WORD` | `val` | [`masc.disasm.api.NO_WORD`](disasm/api.md#constants) |  |
| `VISIBILITY` | `val` | [`masc.disasm.api.VISIBILITY`](disasm/api.md#constants) |  |
| `TYPE` | `val` | [`masc.disasm.api.TYPE`](disasm/api.md#constants) |  |
| `ENTRY` | `val` | [`masc.disasm.api.ENTRY`](disasm/api.md#constants) |  |
| `MARKER` | `val` | [`masc.disasm.api.MARKER`](disasm/api.md#constants) |  |
| `UNTAKEN` | `val` | [`masc.disasm.api.UNTAKEN`](disasm/api.md#constants) |  |
| `DIFFERENCE` | `val` | [`masc.disasm.api.DIFFERENCE`](disasm/api.md#constants) |  |
| `UNPAIRED` | `val` | [`masc.disasm.api.UNPAIRED`](disasm/api.md#constants) |  |
| `HELD` | `val` | [`masc.disasm.api.HELD`](disasm/api.md#constants) |  |
| `NO_WIDTH` | `val` | [`masc.disasm.api.NO_WIDTH`](disasm/api.md#constants) |  |
| `ZEROS` | `val` | [`masc.disasm.api.ZEROS`](disasm/api.md#constants) |  |
| `PAST` | `val` | [`masc.disasm.api.PAST`](disasm/api.md#constants) |  |
| `FOLDED` | `val` | [`masc.disasm.api.FOLDED`](disasm/api.md#constants) |  |
| `MAPPED` | `val` | [`masc.disasm.api.MAPPED`](disasm/api.md#constants) |  |
| `WIDENED` | `val` | [`masc.disasm.api.WIDENED`](disasm/api.md#constants) |  |
| `MARK_SELECTION` | `val` | [`masc.disasm.api.MARK_SELECTION`](disasm/api.md#constants) |  |
| `UNROWED` | `val` | [`masc.disasm.api.UNROWED`](disasm/api.md#constants) |  |
| `RAISED` | `val` | [`masc.disasm.api.RAISED`](disasm/api.md#constants) |  |
| `FRAMES` | `val` | [`masc.disasm.api.FRAMES`](disasm/api.md#constants) |  |
| `FRAME_START` | `val` | [`masc.disasm.api.FRAME_START`](disasm/api.md#constants) |  |
| `FRAME_FUNCTION` | `val` | [`masc.disasm.api.FRAME_FUNCTION`](disasm/api.md#constants) |  |
| `FRAME_POINTER` | `val` | [`masc.disasm.api.FRAME_POINTER`](disasm/api.md#constants) |  |
| `FRAME_ORDER` | `val` | [`masc.disasm.api.FRAME_ORDER`](disasm/api.md#constants) |  |
| `FRAME_RULE` | `val` | [`masc.disasm.api.FRAME_RULE`](disasm/api.md#constants) |  |
| `FRAME_FACTOR` | `val` | [`masc.disasm.api.FRAME_FACTOR`](disasm/api.md#constants) |  |
| `SAVE_WIDTH` | `val` | [`masc.disasm.api.SAVE_WIDTH`](disasm/api.md#constants) |  |
| `UNNAMED` | `val` | [`masc.disasm.api.UNNAMED`](disasm/api.md#constants) |  |
| `Spelling` | `def` | [`masc.disasm.api.Spelling`](disasm/api.md#spelling) | how an instruction is spelled |
| `ALIASES` | `val` | [`masc.disasm.api.ALIASES`](disasm/api.md#constants) |  |
| `FORMS` | `val` | [`masc.disasm.api.FORMS`](disasm/api.md#constants) |  |
| `Options` | `rec` | [`masc.disasm.api.Options`](disasm/api.md#options) | what a disassembly is asked for |
| `unwritten` | `fun` | [`masc.disasm.symbols.unwritten`](disasm/symbols.md#unwritten) | the traits of object `o` that its text in set `s` does not state, which the caller gives the assembler again, as the abi row and the trait rows `build.traits` and `build.state` take |
| `unwritten_facts` | `fun` | [`masc.disasm.symbols.unwritten_facts`](disasm/symbols.md#unwritten_facts) | what object `o` holds that its text in the dialect `d` does not state, appended to `out` a row for each kind it holds: the kinds of fact in the dialect's order, one for all of no kind it names, what the neutral object holds in fields of its own, and its mapping symbols where the pair in `formats` does not expect them, so the assembler does not write them again |
| `Left` | `rec` | [`masc.disasm.symbols.Left`](disasm/symbols.md#left) | how much of a kind an object holds that its text does not state |
| `unwritten_directive` | `fun` | [`masc.disasm.sections.unwritten_directive`](disasm/sections.md#unwritten_directive) | whether the text states nothing of the link directive `w`, as a library to link or an export, which only a warning has a section for |
| `File` | `rec` | [`masc.disasm.api.File`](disasm/api.md#file) | an object file loaded whole through the format registry and read into mink's neutral model, which may borrow from the loaded file |

