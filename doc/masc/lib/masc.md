[masc](../README.md) / [lib](README.md) / **masc**

# masc.lib.masc

the assembler of the mach toolchain, as a library

this is masc's one declared public list: every module a dependent imports is
forwarded here, and every other module of src is internal to masc and may
change without notice. a dependent imports a module by its own path, so the
list is held by review, as nothing in the build enforces it. a module joins
the list when a dependent first imports it and leaves it when the last one
stops, and a change to a module on the list carries a Consumer changes
section naming its downstream port.

Source: [`src/lib/masc.mach`](../../../src/lib/masc.mach)

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `config` | `module` | [`masc.core.config`](../core/config.md) | processor configuration state: what an instruction sets at run time that later instructions' operands read |
| `constraint` | `module` | [`masc.core.constraint`](../core/constraint.md) | the register constraints of a row's operands |
| `ct` | `module` | [`masc.core.ct`](../core/ct.md) | the constant-time class every row references, the set's timing, and the one refusal |
| `diagnostic` | `module` | [`masc.core.diagnostic`](../core/diagnostic.md) | the one diagnostic of text masc reads |
| `dispatch` | `module` | [`masc.core.dispatch`](../core/dispatch.md) | a set's codec record and its decode dispatch, the shape every set's walks read |
| `effect` | `module` | [`masc.core.effect`](../core/effect.md) | the effect record every row references |
| `extension` | `module` | [`masc.core.extension`](../core/extension.md) | the extension catalog of an instruction set and the selections closed over it |
| `field` | `module` | [`masc.core.field`](../core/field.md) | the field-kind contract every instruction set fills in |
| `fixup` | `module` | [`masc.core.fixup`](../core/fixup.md) | the fixups of an instruction set past its operands' own: how its fixup kinds bind to mink's relocation kinds, the kinds no format relocates, the kinds its data and its label differences take, the kinds whose relocation covers a sequence or carries a marker, and how an immediate's pc-relative kind folds into a number |
| `footprint` | `module` | [`masc.core.footprint`](../core/footprint.md) | the footprint of an instruction: every register, flag, access, order, stack change and transfer it makes, the one query an allocator asks |
| `form` | `module` | [`masc.core.form`](../core/form.md) | the encoding form of one instruction: the choices among encodings of one row's value that no extension decides |
| `index` | `module` | [`masc.core.index`](../core/index.md) | the sorted indexes every table that is looked up by name or number shares |
| `inst` | `module` | [`masc.core.inst`](../core/inst.md) | the encoded instruction value: a row and its operand values |
| `invert` | `module` | [`masc.core.invert`](../core/invert.md) | the inverse of each conditional branch row of an instruction set |
| `mode` | `module` | [`masc.core.mode`](../core/mode.md) | assembler modes: how a set reads its source, apart from what it selects |
| `operand` | `module` | [`masc.core.operand`](../core/operand.md) | the operand model every instruction set fills in |
| `query` | `module` | [`masc.core.query`](../core/query.md) | the queries over a row's effect given its operand values: where control goes, how it orders memory, an operand's role, the registers it touches, a fixed register, an address's relation to a register |
| `quantity` | `module` | [`masc.core.quantity`](../core/quantity.md) | a quantity that scales with the implementation, the selection or the state code runs under, as the vector length or risc-v's xlen |
| `register` | `module` | [`masc.core.register`](../core/register.md) | the register model every instruction set fills in |
| `relax` | `module` | [`masc.core.relax`](../core/relax.md) | the relaxation rows of an instruction set |
| `requirement` | `module` | [`masc.core.requirement`](../core/requirement.md) | what a selection and the state code runs under must hold for something to exist |
| `row` | `module` | [`masc.core.row`](../core/row.md) | the row schema every instruction set fills in |
| `set` | `module` | [`masc.core.set`](../core/set.md) | the registration record of an instruction set, and the registry shape |
| `state` | `module` | [`masc.core.state`](../core/state.md) | execution state: the axes code runs under, and the context every reader takes |
| `stream` | `module` | [`masc.core.stream`](../core/stream.md) | the state a typed stream keeps across its instructions, and the spelling of its stack types |
| `switch` | `module` | [`masc.core.switch`](../core/switch.md) | how code switches a state value itself, as data of each set |
| `unmet` | `module` | [`masc.core.unmet`](../core/unmet.md) | what a context leaves unmet of a requirement, and the one wording of a requirement and of what it leaves unmet |
| `codec` | `module` | [`masc.codec`](../codec.md) | the encode and decode walks over a row's fields, and decode dispatch |
| `build` | `module` | [`masc.build`](../build.md) | the instruction-level builder: encodes into sections of a mink object, with labels, relaxation, relocations and its statement record |
| `build_emit` | `module` | [`masc.build.emit`](../build/emit.md) | the statements a section takes: instructions in their shortest admitted form, data, fills, alignment and values |
| `build_frame` | `module` | [`masc.build.frame`](../build/frame.md) | frames and constant-time ranges: the rules a function's frame follows and the ranges mink keeps, stated at statements |
| `build_label` | `module` | [`masc.build.label`](../build/label.md) | labels: naming, stemming, defining, exposing and equating them, and the relocations a source states by hand |
| `build_refusal` | `module` | [`masc.build.refusal`](../build/refusal.md) | why the builder refused a call: the typed refusal and the wording of every defect it names |
| `build_section` | `module` | [`masc.build.section`](../build/section.md) | the builder's sections: opening, grouping, ordering and switching them, and the cursor each keeps |
| `build_state` | `module` | [`masc.build.state`](../build/state.md) | the builder's state: its sections, fragments, labels and records, and the reads every part of it shares |
| `build_stats` | `module` | [`masc.build.stats`](../build/stats.md) | what a builder measures of its work when the caller asks |
| `build_trait` | `module` | [`masc.build.trait`](../build/trait.md) | the traits an object states: what the source and its instructions say, and what the object's format is given at finish |
| `emit` | `module` | [`masc.emit`](../emit.md) | the instruction-level api: code emitted one instruction at a time by row and operands |
| `emit_cfi` | `module` | [`masc.emit.cfi`](../emit/cfi.md) | call frame facts as calls on the builder, by masc register and by offsets that may scale |
| `emit_line` | `module` | [`masc.emit.line`](../emit/line.md) | the line facts of an object: a file table and one location per run of instructions, as calls on the builder |
| `emit_listing` | `module` | [`masc.emit.listing`](../emit/listing.md) | the builder's listing: source text printed from its statement record, which assembles alone to the same object |
| `inline` | `module` | [`masc.inline`](../inline.md) | inline assembly for mach: parsing and effects at sema time, encoding after register allocation |
| `walk` | `module` | [`masc.walk`](../walk.md) | walks over encoded code driven by instruction effects, such as the constant-time check |
| `isa` | `module` | [`masc.isa`](../isa.md) | the registration of instruction sets, one module per set beside this one |
| `dialect` | `module` | [`masc.format.dialect`](../format/dialect.md) | the assembly dialect of each object format and architecture, the format facts masc owns |
| `aarch64_field` | `module` | [`masc.isa.aarch64.field`](../isa/aarch64/field.md) | the aarch64 field kinds and the field table the generated rows encode by |
| `aarch64_gen_extension` | `module` | [`masc.isa.aarch64.gen_extension`](../isa/aarch64/gen_extension.md) | generated by gen aarch64 from aarchmrs, llvm-aarch64 and aarch64-overlay at aarchmrs 2026-09_rel (AARCHMRS_OPENSOURCE_A_profile_FAT-2026-09.tar.gz, sha256 d5bf3f538663fb18be081ba8e9f08b188ed06f81dd19d4aa2da5b2795103a4ec), llvm-aarch64 7ddb67460b168b17ebb263dc99bf956b56d7e517, AARCHMRS 2026-09_rel, Arm A64 ISA XML 2026-09, do not edit |
| `aarch64_gen_register` | `module` | [`masc.isa.aarch64.gen_register`](../isa/aarch64/gen_register.md) | generated by gen aarch64 from aarch64-registers and aarchmrs at aadwarf64 bd017eeca341c06915b9a02ae111b480416d248f, llvm CodeViewRegisters.def 7ddb67460b168b17ebb263dc99bf956b56d7e517, sail-arm 1bf2e5574ba9d704639a28401b6a387dcb113cae, AARCHMRS 2026-09_rel, aarchmrs 2026-09_rel (AARCHMRS_OPENSOURCE_A_profile_FAT-2026-09.tar.gz, sha256 d5bf3f538663fb18be081ba8e9f08b188ed06f81dd19d4aa2da5b2795103a4ec), do not edit |
| `aarch64_gen_row` | `module` | [`masc.isa.aarch64.gen_row`](../isa/aarch64/gen_row.md) | generated by gen aarch64 from aarchmrs, aarch64-overlay and aarch64-registers at aarchmrs 2026-09_rel (AARCHMRS_OPENSOURCE_A_profile_FAT-2026-09.tar.gz, sha256 d5bf3f538663fb18be081ba8e9f08b188ed06f81dd19d4aa2da5b2795103a4ec), AARCHMRS 2026-09_rel, Arm A64 ISA XML 2026-09, aadwarf64 bd017eeca341c06915b9a02ae111b480416d248f, llvm CodeViewRegisters.def 7ddb67460b168b17ebb263dc99bf956b56d7e517, sail-arm 1bf2e5574ba9d704639a28401b6a387dcb113cae, do not edit |
| `aarch64_gen_row_index` | `module` | [`masc.isa.aarch64.gen_row_index`](../isa/aarch64/gen_row_index.md) | generated by gen aarch64 from aarchmrs, aarch64-overlay and aarch64-registers at aarchmrs 2026-09_rel (AARCHMRS_OPENSOURCE_A_profile_FAT-2026-09.tar.gz, sha256 d5bf3f538663fb18be081ba8e9f08b188ed06f81dd19d4aa2da5b2795103a4ec), AARCHMRS 2026-09_rel, Arm A64 ISA XML 2026-09, aadwarf64 bd017eeca341c06915b9a02ae111b480416d248f, llvm CodeViewRegisters.def 7ddb67460b168b17ebb263dc99bf956b56d7e517, sail-arm 1bf2e5574ba9d704639a28401b6a387dcb113cae, do not edit |
| `aarch64_set` | `module` | [`masc.isa.aarch64.set`](../isa/aarch64/set.md) | the aarch64 set's registration record |
| `riscv_gen_extension` | `module` | [`masc.isa.riscv.gen_extension`](../isa/riscv/gen_extension.md) | generated by gen riscv from riscv-extensions at riscv-isa-manual 36fdac54a526aedc46c15621c2af0b40905446c9, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, do not edit |
| `riscv_gen_register` | `module` | [`masc.isa.riscv.gen_register`](../isa/riscv/gen_register.md) | generated by gen riscv from riscv-opcodes, riscv-extensions and riscv-overlay at riscv-opcodes 5783cf3bea312a48d28e3e2c8a2fcb55603e4bed, riscv-isa-manual 36fdac54a526aedc46c15621c2af0b40905446c9, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, riscv-elf-psabi-doc 48969b7, do not edit |
| `riscv_gen_row` | `module` | [`masc.isa.riscv.gen_row`](../isa/riscv/gen_row.md) | generated by gen riscv from riscv-opcodes, riscv-extensions and riscv-overlay at riscv-opcodes 5783cf3bea312a48d28e3e2c8a2fcb55603e4bed, riscv-isa-manual 36fdac54a526aedc46c15621c2af0b40905446c9, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, riscv-elf-psabi-doc 48969b7, do not edit |
| `riscv_gen_row_index` | `module` | [`masc.isa.riscv.gen_row_index`](../isa/riscv/gen_row_index.md) | generated by gen riscv from riscv-opcodes, riscv-extensions and riscv-overlay at riscv-opcodes 5783cf3bea312a48d28e3e2c8a2fcb55603e4bed, riscv-isa-manual 36fdac54a526aedc46c15621c2af0b40905446c9, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, riscv-elf-psabi-doc 48969b7, do not edit |
| `riscv_mode` | `module` | [`masc.isa.riscv.mode`](../isa/riscv/mode.md) | the risc-v assembler modes |
| `riscv_set` | `module` | [`masc.isa.riscv.set`](../isa/riscv/set.md) | the risc-v set's registration record |
| `x86_gen_extension` | `module` | [`masc.isa.x86.gen_extension`](../isa/x86/gen_extension.md) | generated by gen x86 from x86-extensions at Intel SDM 325462-093US, Intel ISE 319433-062, Intel AVX10.2 361050-005US, Intel APX 355828-009US, x86-64 psABI e1ce098331da5dbd66e1ffc74162380bcc213236, AMD APM 24594 3.28, XED 0bcb6237345c5066726dcc08b3d87928df3b5b26, llvm-project bd58c858ea9b5a41716cd8e09935904cf2470d7b, do not edit |
| `x86_gen_register` | `module` | [`masc.isa.x86.gen_register`](../isa/x86/gen_register.md) | generated by gen x86 from x86-registers and x86-extensions at x86-64 psABI e1ce098331da5dbd66e1ffc74162380bcc213236, i386 psABI 20ec676cd56d41f6141037edfbeeb2b0681c6fb4, llvm CodeViewRegisters.def db9b595ae3b30d67bd4068f80c651f97eb4dea2d, microsoft-pdb cvconst.h 805655a, XED 0bcb6237345c5066726dcc08b3d87928df3b5b26, Intel SDM 325462-093US, Intel APX 355828-009US, Intel ISE 319433-062, Intel AVX10.2 361050-005US, AMD APM 24594 3.28, llvm-project bd58c858ea9b5a41716cd8e09935904cf2470d7b, do not edit |
| `x86_gen_row` | `module` | [`masc.isa.x86.gen_row`](../isa/x86/gen_row.md) | generated by gen xed from xed, x86-extensions, x86-overlay, llvm-cpuid and x86-registers at xed 0bcb6237345c5066726dcc08b3d87928df3b5b26, Intel SDM 325462-093US, Intel ISE 319433-062, Intel AVX10.2 361050-005US, Intel APX 355828-009US, x86-64 psABI e1ce098331da5dbd66e1ffc74162380bcc213236, AMD APM 24594 3.28, XED 0bcb6237345c5066726dcc08b3d87928df3b5b26, llvm-project bd58c858ea9b5a41716cd8e09935904cf2470d7b, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, AMD APM 24594 3.38, Intel DOIT instructions 768547 2026-02-23, Intel TDX CPU Architectural Extensions 343754-002US, VIA PadLock Programming Guide 1.66, llvm-cpuid 7ddb67460b168b17ebb263dc99bf956b56d7e517, i386 psABI 20ec676cd56d41f6141037edfbeeb2b0681c6fb4, llvm CodeViewRegisters.def db9b595ae3b30d67bd4068f80c651f97eb4dea2d, microsoft-pdb cvconst.h 805655a, do not edit |
| `x86_gen_row_index` | `module` | [`masc.isa.x86.gen_row_index`](../isa/x86/gen_row_index.md) | generated by gen xed from xed, x86-extensions, x86-overlay, llvm-cpuid and x86-registers at xed 0bcb6237345c5066726dcc08b3d87928df3b5b26, Intel SDM 325462-093US, Intel ISE 319433-062, Intel AVX10.2 361050-005US, Intel APX 355828-009US, x86-64 psABI e1ce098331da5dbd66e1ffc74162380bcc213236, AMD APM 24594 3.28, XED 0bcb6237345c5066726dcc08b3d87928df3b5b26, llvm-project bd58c858ea9b5a41716cd8e09935904cf2470d7b, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, AMD APM 24594 3.38, Intel DOIT instructions 768547 2026-02-23, Intel TDX CPU Architectural Extensions 343754-002US, VIA PadLock Programming Guide 1.66, llvm-cpuid 7ddb67460b168b17ebb263dc99bf956b56d7e517, i386 psABI 20ec676cd56d41f6141037edfbeeb2b0681c6fb4, llvm CodeViewRegisters.def db9b595ae3b30d67bd4068f80c651f97eb4dea2d, microsoft-pdb cvconst.h 805655a, do not edit |
| `x86_set` | `module` | [`masc.isa.x86.set`](../isa/x86/set.md) | the x86 set's registration record |
| `wasm_body` | `module` | [`masc.isa.wasm.body`](../isa/wasm/body.md) | a wasm function body's instructions, read from their text and encoded in the stream's order |
| `wasm_fixup` | `module` | [`masc.isa.wasm.fixup`](../isa/wasm/fixup.md) | the wasm fixup kinds, the sites their relocations patch and their binding to mink's relocation kinds |
| `wasm_gen_extension` | `module` | [`masc.isa.wasm.gen_extension`](../isa/wasm/gen_extension.md) | generated by gen wasm from wasm-features at WebAssembly Specification release 3.0 (tag wg-3.0), threads proposal cc535ada1aa21cfaa3cabf3ac73b89acef78a0a0, llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, wabt 1.0.42 ff0ef7e0009402740c805a9744c09b05be063e48, do not edit |
| `wasm_gen_row` | `module` | [`masc.isa.wasm.gen_row`](../isa/wasm/gen_row.md) | generated by gen wasm from wabt, wasm-spec, wasm-overlay and wasm-features at wabt ff0ef7e0009402740c805a9744c09b05be063e48, wasm-spec 9d36019973201a19f9c9ebb0f10828b2fe2374aa, WebAssembly Specification release 3.0 (tag wg-3.0, 9d36019973201a19f9c9ebb0f10828b2fe2374aa), threads proposal cc535ada1aa21cfaa3cabf3ac73b89acef78a0a0, wabt 1.0.42 ff0ef7e0009402740c805a9744c09b05be063e48, WebAssembly Specification release 3.0 (tag wg-3.0), llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, do not edit |
| `wasm_gen_row_index` | `module` | [`masc.isa.wasm.gen_row_index`](../isa/wasm/gen_row_index.md) | generated by gen wasm from wabt, wasm-spec, wasm-overlay and wasm-features at wabt ff0ef7e0009402740c805a9744c09b05be063e48, wasm-spec 9d36019973201a19f9c9ebb0f10828b2fe2374aa, WebAssembly Specification release 3.0 (tag wg-3.0, 9d36019973201a19f9c9ebb0f10828b2fe2374aa), threads proposal cc535ada1aa21cfaa3cabf3ac73b89acef78a0a0, wabt 1.0.42 ff0ef7e0009402740c805a9744c09b05be063e48, WebAssembly Specification release 3.0 (tag wg-3.0), llvm-project 7ddb67460b168b17ebb263dc99bf956b56d7e517, do not edit |
| `wasm_kind` | `module` | [`masc.isa.wasm.kind`](../isa/wasm/kind.md) | the wasm field kinds by their index in the set's field table, its index spaces and its catch kinds |
| `wasm_leb` | `module` | [`masc.isa.wasm.leb`](../isa/wasm/leb.md) | wasm's LEB128 integers, as its binary format reads them |
| `wasm_object` | `module` | [`masc.isa.wasm.object`](../isa/wasm/object.md) | a wasm module made as mink's neutral object |
| `wasm_stream` | `module` | [`masc.isa.wasm.stream`](../isa/wasm/stream.md) | the state a wasm module's stream keeps across its instructions |
| `wasm_text` | `module` | [`masc.isa.wasm.text`](../isa/wasm/text.md) | the tokens of wasm's text format |
| `wasm_valtype` | `module` | [`masc.isa.wasm.valtype`](../isa/wasm/valtype.md) | masc's codes of wasm value types, as its stream holds them and as mink's wasm facts state them |
| `spirv_gen_extension` | `module` | [`masc.isa.spirv.gen_extension`](../isa/spirv/gen_extension.md) | generated by gen spirv from spirv-overlay at SPIR-V 1.6 revision 7, SPIRV-Tools v2026.4 ef96ed763b43b59b33b31b362f09a02b729fa1c9, do not edit |
| `spirv_gen_operand` | `module` | [`masc.isa.spirv.gen_operand`](../isa/spirv/gen_operand.md) | generated by gen spirv from spirv-overlay at SPIR-V 1.6 revision 7, SPIRV-Tools v2026.4 ef96ed763b43b59b33b31b362f09a02b729fa1c9, do not edit |
| `spirv_gen_row` | `module` | [`masc.isa.spirv.gen_row`](../isa/spirv/gen_row.md) | generated by gen spirv from spirv-overlay at SPIR-V 1.6 revision 7, SPIRV-Tools v2026.4 ef96ed763b43b59b33b31b362f09a02b729fa1c9, do not edit |
| `spirv_gen_row_index` | `module` | [`masc.isa.spirv.gen_row_index`](../isa/spirv/gen_row_index.md) | generated by gen spirv from spirv-overlay at SPIR-V 1.6 revision 7, SPIRV-Tools v2026.4 ef96ed763b43b59b33b31b362f09a02b729fa1c9, do not edit |
| `spirv_kind` | `module` | [`masc.isa.spirv.kind`](../isa/spirv/kind.md) | the spir-v field kinds by their index in the set's field table, its id spaces and its handle kinds |

