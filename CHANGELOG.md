# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.11.1] - 2027-01-01

### Fixed

- On x86, `esp`, `sp` and `spl` are marked as the stack pointer, as `rsp` was (#864). A caller that counts or picks free registers of those widths no longer takes one of them for free. What masc assembles is unchanged.

## [0.11.0] - 2026-12-30

### Added

- `.loh` states linker optimization hints in AArch64 Mach-O objects. The assembler, listing and disassembler use labels to name the instructions a linker may shorten together (#849).

### Changed

- masc and its table generator require mink `^0.12.1`.
- `live_support` is a section flag in mink 0.12. The separate attribute bits, `dialect.attribute_bits`, `refusal.NO_ATTRIBUTES` and the `attributes` argument of `asm.core.macho_header` are gone. Code building sections should set `mink.model.section.SUPPORT` in the flags instead (#849).

### Fixed

- A quoted symbol can take a binding specifier, as in `"a@b"@PAGEOFF+8`. Listings preserve the quotes when a name would be read as a register (#859).

## [0.10.11] - 2026-12-29

### Fixed

- `name = value` in an inline block is refused with the rule, as `.set` is there. 0.10.10 read it and gave the name no value, so an instruction that used it referred to a symbol outside the block (#849).

## [0.10.10] - 2026-12-29

### Added

- The assembler, the listing and the disassembler state more of a Mach-O object: `.alt_entry`, `.no_dead_strip` and `.weak_def_can_be_hidden` for symbols, `no_dead_strip` and `live_support` for a section, `.build_version` and `.macosx_version_min` for the system it is built for, which was always macOS 0.0, and `.data_region` with `.end_data_region` for data among code (#849).
- `.variant_pcs` on AArch64 and `.variant_cc` on RISC-V mark an ELF function of a variant calling convention, which a dynamic loader binds as it loads (#849).
- `name = value` is read as `.set`, for every format (#849).
- `masc disassemble` notes on stderr what the text of an ELF or Mach-O object does not state, as it did for COFF (#849).
- A Mach-O object with a section in a segment of its own naming is read, as clang's `-fcoverage-mapping` writes. It was refused (briar-systems/mink#911).

### Changed

- masc requires mink `^0.11.11`.
- A Mach-O symbol equated to an offset from another is an alternate entry, as clang has it. It cut the other symbol's code in two for a linker that moves or drops each symbol's code alone (#849).
- The bytes a Mach-O object lists as data among code are disassembled as data, where a jump table was read as instructions (#849).

### Fixed

- `.section __TEXT,__lit,16byte_literals` was refused, though masc writes it so itself (#849).
- A Mach-O object with a `no_dead_strip` or `live_support` section, as Objective-C, asan and profiling objects have, was refused (#849).

## [0.10.9] - 2026-12-28

### Added

- The SPIR-V typings state the version from which `OpSelect` takes a composite other than a vector, and which operand is then a scalar, as `Typing.composite` (#842).
- `masc disassemble` notes on stderr what the text of a COFF object does not state, a line for each kind with how many there are: the file's timestamp and characteristics, a section's characteristics, checksum, number and length, a symbol's storage class and type, function definition records and mapping symbols. `-q` drops the notes (#843).

### Changed

- masc requires mink `^0.11.10`.
- An AArch64 COFF object's `$x` is read as a mapping symbol and no longer printed as a label. `$d` marks data in its code, which is printed as bytes (#843).

### Fixed

- An AArch64 COFF object with more than one `$x`, as GNU as writes, was refused as "two symbols of one name" (#843).

## [0.10.8] - 2026-12-28

### Added

- A COFF `.section` takes a selection with no symbol after it, as `.section .pdata$f, "dr", discard`, for a section only its own symbol leads (briar-systems/mink#890). Only an unwind section, under any selection but `associative`, or a section under `one_only` may leave the symbol out. `build.section.select` states the same, `lone_rule` reads it, and `Sections.lone` of a dialect says how its format holds it.
- The SPIR-V typings state the stride every cooperative matrix load and store passes, as a `Presence` whose `when` is `ABSENT`, and which instructions take an object of a bfloat16 type, as an `Encoding` read by `encoding_of` and `encoding_admits` (#835). `Presence` has `why`, the rule the operand is there by.

### Changed

- masc requires mink `^0.11.7`.
- A refusal raised once the text has ended names the label it is about and points at the statement that places it or gives it a value. It pointed at line 1 for a label nothing refers to (#839). One about a reference to the label still points at the reference. `asm.model.Refusal` has `name` and the builder's `Refusal` has `refers`.

### Fixed

- A COFF COMDAT section only its own section symbol leads, as mingw compilers write `.pdata$name` and `.xdata$name`, keeps its selection when it is disassembled and assembled again. A link of the result kept every copy (briar-systems/mink#890).

## [0.10.7] - 2026-12-28

### Added

- `flh`, `fsh`, `fmv.h.x` and `fmv.x.h` are accepted under `zfbfmin` as well, which includes them, where they needed `zfhmin` (#823).
- A COFF `.section` takes `unique, N` after its flags or its selection, which opens it apart from the others of its name as on ELF (#817).

### Changed

- masc requires mink `^0.11.6`.
- In the dialect rows `Dialect.unique` and `Dialect.leading` replace `Dialect.apart` and its tag `Apart`, and `Dialect.sectioned` is new. `asm.core.coff_header` takes the unique word and number.

### Fixed

- Every object masc writes disassembles to a source that assembles back to it, on Mach-O and COFF as on ELF (#817). Several plain COFF sections of one name were refused, and a Mach-O section offset and a record that names its target's section did not read back.

## [0.10.6] - 2026-12-26

### Changed

- masc requires mink `^0.11.5`.

## [0.10.5] - 2026-12-25

### Changed

- masc requires std `^11.10.0` and mink `^0.11.4`.

## [0.10.4] - 2026-12-24

### Changed

- masc requires std `^11.6.0` and mink `^0.11.3`.

### Fixed

- The constant-time walk accepts a call, declassify point or seed on a side a decided jump never takes, where it refused the function. Unoptimised riscv64 code of a branch on a constant holds one. A point nothing leads to, or within an instruction, is still refused (#828).

## [0.10.3] - 2026-12-23

### Changed

- masc requires std `^11.1.0` and mink `^0.11.2`. std's `Map` is faster with integer keys, and on macOS a wait for a child process no longer hangs now and then.

## [0.10.2] - 2026-12-23

### Changed

- The released programs are built with mach 8.24.0. The source is that of 0.10.1.

## [0.10.1] - 2026-12-22

### Fixed

- The constant-time walk follows a register copied by a bitwise or, or exclusive or, with zero, as AArch64's `mov x19, x8` is encoded. It took the copy for an unknown address, so it refused correct functions that return a record of secret and public fields by reference and make a call, such as SHA-256's `secret_init` in mach-crypto built without optimization for AArch64. New in 0.10.0.

## [0.10.0] - 2026-12-22

masc 0.10.0 comes out of a review of the whole assembler library and its program. It fixes assembly that was encoded wrongly or refused, disassembly that did not read back, and gaps in the constant-time walk, and it moves to std 11 and mink 0.11.0. The library's API changes in the places listed first. Some source that used to assemble, and some code the walk used to pass, is now refused. `mach` stays `^8`.

### Breaking

- masc requires std `^11.0.0` and mink `^0.11.0`, with yaml `^0.2.0`, deflate `^0.2.0`, zstd `^0.2.0` and crypto `^0.31.0`.
- The `masc.emit` instruction constructors are removed: `start`, `register`, `immediate`, `relative`, `symbol`, `memory`, `enumerant`, `condition`, `list`, `id`, `literal`, `formed`, `absent` and `SURPLUS`. Fill `Instruction{step: relax.Emitted{row, marker: operand.NO_FIXUP, ...}, given}` and `step.values[k]`, and pass it to `put` or `sequence`, which check it.
- The builder's write phase is removed. `build.state.Writer` is `{name, context, record}` with `record` required, so drop `write: nil`. `Snapshot` is `{labels, names}`, and `Builder.taken` and `refusal.SEALED` are gone.
- The float literal family moved from `masc.asm.model` to the new `masc.syntax.float` with the same names: `FloatForm`, `Float`, `float_literal`, `float_bits`, `Specials`, `IEEE`, `ONE_NAN`, `FINITE`, `Encoding`, `ieee_encoding`, `extended`, `encoded_bits`, `Read` and `as_ieee`. Add `use float: masc.syntax.float;` and write `float.X` for `model.X`.
- `masc.inline.encode` takes `out: *Encoded` in place of `uses` and `steps`. Make it with `encoded_init(a)` and release it with `encoded_dnit`. It also holds every symbolic operand the block wrote (`Encoded.references`), which a consumer needs to give the constant-time walk its sites.
- `core.field.Field.data` is removed. A row now holds the record its field kinds read (`Fields.data`, passed as `Encoder.data` and `Decoder.data`), `Kind.check` takes the row's record, and `operand.Shape.memory` is a `*Memory`.
- A selection keeps what was named apart from its members: `core.extension.Selection` is `{catalog, named, members, stated}` and `Request` gains `members`. Only a `Selection` literal you build yourself changes. `extension.reopen(a, s)` starts a request from a selection.
- `codec.narrow.lifts` and `lifted` return a `res` that carries a refused allocation. Test `sel r.err` and read the answer from `r.ok`.
- `inline.Immediate` has a new field `value`. Set it to a constant you know, so that an instruction which cannot take every value of the constraint's width can still be chosen.
- `build.refusal.NO_INSTRUCTION` is now `NOTHING_FOLLOWS`.
- `format.dialect.Sections` gains `plain`, `format.dialect.Apart.leader` is a `*Leading{rule, alone}`, `asm.core.conventional` takes the dialect's sections and `asm.core.kind_directive` no longer takes a disposition.
- `disasm.model.MARK_SPELLING` is removed, since a code mark's selection is read at any length.
- `walk.memory.everywhere_typed`, `disasm.data.data_run` and `disasm.data.realign` lose the parameters that nothing read or that every caller gave the same value.
- AArch64 no longer declares a `*row.Row` constant for each row. Name a row as in the other instruction sets, by `?gen_row.ROWS[gen_row_index.X]` or `row.at`.
- Functions nothing called are removed: `build.frame.framed` (use `frame_count`), `core.constraint.touched` and `kills` (use `touched_writes` and `footprint.kills_of`), `core.ct.within`, `core.extension.implied`, `core.footprint.within`, `core.row.marked`, `core.state.same`, `core.stream.reserved`, `core.layout.slices` and `slice_of`, `cli.layout.verb_word`, `isa.riscv.csr.state`, `isa.wasm.valtype.is_funcref` and `syntax.alias.excludes`.

### Added

- `.cfi_negate_ra_state` is read, listed and disassembled, with `emit.cfi.negate_ra_state` and `refusal.NO_SIGNING`.
- ELF indirect functions (`.type name, @gnu_indirect_function`) and SFrame sections, and `.section` takes a type by number.
- AArch64 `smstart` and `smstop` switch the streaming mode for the statements after them, and `.streaming` and `.nonstreaming` state it where control arrives another way.
- `masc.inline.admits(b, k, at)` answers whether a block takes the address `at` for memory operand `k`.
- `disasm.WARNED` and `disasm.UNSIGNED`, and `disasm.unwritten_directive`. `masc disassemble` notes each link directive its text leaves out.
- The x86 instruction pointer has its DWARF number, so `.cfi_undefined rip` can be stated.
- `build.refusal.Refusal.at` gives the place in the object that the layout refused, and a relocation the format cannot map states its section and offset.
- `masc.core.row.CODE_SIZED` marks the x86 rows whose unsized memory operand takes the code width.

### Changed

- A bare `pushf` or `popf` is refused in 64-bit code, where it read as the 16-bit form. Write `pushfq` or `popfq`, or `pushfw` or `popfw` for the 16-bit form.
- `.comm` and `.lcomm` alignment is read in the format's own unit. On Mach-O and PE the third operand is a power of two, so write `4` for a 16 byte boundary where you wrote `16`. ELF still reads bytes.
- An assembled COFF section under no selection, such as `.text`, `.data` or `.CRT$XCU`, is a plain section that a link always keeps. A listing or disassembly states a droppable one as `one_only`.
- A COFF section's flag letters win over the flags of its kind, so `.section .CRT$XCU,"dr"` is read-only where it was written writable.
- An x86 register name is a register in every operand position. It is no longer read as a symbol where the selection does not admit the register.
- Removing an extension, as with `+sve2p2+sme+nosme`, keeps the extensions you named that a combination also implied.
- A line location attaches to the next instruction or data of its section, where it waited for the next instruction.
- Assembly now refuses: a wasm import after a definition, text after a wasm table's inline element segment, and re-entering a COMDAT section under another selection rule.
- SPIR-V extended instructions require the version and extensions the grammar states, not only the capabilities.
- AArch64 store-exclusives, RISC-V `sc` and writes under a predicate or mask are described as writes that may not happen.
- The constant-time walk refuses code it used to pass: a secret register bit offset on x86 `bt`, `bts`, `btr` and `btc` with a memory operand, a secret in a register a system call or hypercall reads, a jump out of the function or code running off its end with no call model while anything is secret, and a RISC-V vector store sized by a `vl` set before a call. A store that may write nothing no longer makes the memory under it public.
- `masc disassemble` refuses a relocatable wasm object, saying that the text format has no syntax for its symbols and relocations.
- Disassembly is faster: a 46,000 line x86-64 object takes 44% fewer instructions and an 8,900 line AArch64 one 64% fewer. Listing and disassembling an object with many sections no longer grows with the square of their number.
- x86 row tables are smaller.

### Fixed

Assembler and encoder

- An instruction keeps its encoding form, such as `{rex}`, through branch relaxation.
- RISC-V vector type words are read without regard to case.
- AArch64 SVE `adr` accepts an extend with no amount or with `#0`.
- A block comment inside a statement no longer ends it.
- Zero data in a section that holds no bytes, such as `.long 0` in `.bss`, counts as size.
- `.lcomm` and local `.comm` storage goes in the format's zero-fill section, which on Mach-O was a section the link mapped with no access, and has an object kind and size.
- A common symbol takes the kind its format holds it as, so `.comm` assembles on COFF.
- A private label's `.type` and `.size` stay on the symbol the object keeps.
- A weak definition moved to its default on COFF is followed through equates and label differences.
- A finish refused for an open frame or constant-time range changes nothing, so the frame can still be closed.
- A plain wasm `else` with an empty arm is kept, and `(ref func)` element segments read their items as expressions.
- A widened or narrowed SPIR-V selection accepts `OpCapability` and `OpExtension` additions.
- A failed allocation while lifting narrowings is reported.
- A diagnostic keeps mink's cause, and its caret stays under its byte after tabs.

Inline assembly

- A refused operand is the one that moves to another place, so blocks with constant operands are no longer refused.
- A named constant is accepted as an immediate where its value fits the instruction.

Disassembly and listing

- Objects with two symbols of one name, such as statics joined by `ld -r`, assemble again.
- Relocations into the line table, frames with another compiler's alignment factors, long RISC-V code marks and a system library's notes, priorities and warnings are read back.
- Labels stand only where a statement starts, so a jump table no longer splits instructions.
- A branch the assembler would shorten is kept long, and a resolved RISC-V `jal` keeps its number.
- A label a branch names is no longer dropped beside a sequence such as `lla`.
- A section whose COMDAT group has an empty signature is refused with the reason.
- A Mach-O section stated without a segment is listed in the one its object has.

Constant-time walk

- `masc walk` follows a function's relocations, so jumps the link resolves and values it fills are no longer read as zero.
- A RISC-V `vsetvli` with a stated length reads no earlier configuration state.
- Every register and extent list of a call model is validated.

Other

- Reading a wasm export's name no longer reads freed memory.
- Resolving `%pcrel_lo` operands is bounded in depth.
- Expression nesting is limited to 256 levels.
- SPIR-V ids are held to the universal id bound.
- Escaped frame rules are owned by the object they are stated on.
- A SPIR-V extended instruction set name is compared within its length.

## [0.9.8] - 2026-12-22

### Added

- SPIR-V: the operands and results that are cooperative matrices are stated as handles of the kind `spirv_kind.COOPERATIVE_MATRIX`, and the rows of `OpCooperativeMatrixLoadKHR`, `OpCooperativeMatrixStoreKHR` and `OpCooperativeMatrixMulAddKHR` state what types they take (#821).
- SPIR-V: a row's typing states its `parts` (`masc.isa.spirv.typing.Part`), what one operand of a handle's type must be: a value, or what another operand's handle states there, as the rows of the right matrix of a multiply are the columns of the left (#821).

## [0.9.7] - 2026-12-17

### Added

- A row names its `wider` row, the form of the same operation that reaches registers past the row's own (x86's evex forms reaching xmm16 to xmm31, and apx forms reaching r16 to r31), with `row.narrow_of` mapping their operands. A pair holds only where the wider row computes the same bits with its optional mask absent. Forms whose mnemonics differ, such as `vmovdqu` and `vmovdqu32` or `vpand` and `vpandd`, are paired from a data file citing the Intel SDM. 1259 rows carry one (#813).

### Changed

- An x86 scalar or move operand counts as the full width of its register class when vex and evex forms are matched, so 193 evex scalar rows now give way to their shorter vex twin, as the packed rows already did. A twin is chosen after its timing is known, so one at the row's own opcode that keeps the row's timing wins (#813).

## [0.9.6] - 2026-12-17

### Added

- An alignment can state a span, the label its region of code ends at, and then pads only where the region would otherwise touch one more boundary block than its length needs, so at most (S-1) mod n bytes for a region of S bytes. The padding is worked out from the settled encodings. A span holding another span alignment is refused (#1364).

### Fixed

- An x86 address term is read as a register only when the register is the whole token, so a symbol such as `cs.mach` or `eipx` is read as a symbol (#808).

## [0.9.5] - 2026-12-16

masc takes mink `^0.10.6`.

### Fixed

- An x86 memory operand under an opmask no longer reports its inactive lanes as accessed, so a masked load or store is read for only the lanes it touches (#806).

### Changed

- Disassembly and the instruction walk are each split into separate stages behind the existing API, with their designs in `doc/disasm-implementation.md` and `doc/walk-implementation.md` (#806).

## [0.9.4] - 2026-12-14

### Fixed

- An EVEX destination that is read only because a merging opmask governs it is stated as written alone when the opmask is left out or `{z}` zeroes (Intel SDM Vol 1 15.6.1). Destinations that the instruction itself reads, such as the fma, vpternlog, vpermt2 and vpermi2, vpdp* and vfixupimm families, stay read and written. 2683 rows take the new rules, and no encoding changes. The constant-time walk reads each operand's resolved role, so an unmasked `vcvttps2dq zmm1, zmm0` is no longer refused for what `zmm1` held before (#802).

## [0.9.3] - 2026-12-13

### Fixed

- The x86 string rows (`stos`, `movs`, `lods`, `scas`, `cmps`, `ins` and `outs`, with or without a repeat prefix) state that they read and advance their pointer registers, `rdi` and `rsi`. They had stated no implicit register write, so an allocator or checker reading the tables believed a value still sat in `rdi` or `rsi` after the instruction (#799).

### Changed

- The static library's release archive is named `libmasc-<version>-<target>`, after the artifact key `libmasc` (was `masc-lib`). Output paths are unchanged (#796).
- `gen` reads mach-json 0.2.0 documents through its accessors. Every generated table is unchanged.

## [0.9.2] - 2026-12-11

### Fixed

- `register.held_members` is a lookup. The view keeps, for each class, one past the highest number of a row it admits, set as `admit` admits the row. Before, each call counted down the class's members, and mirl 0.19's selection calls it for every row it tries, which made mach compile 18% more slowly (#792).

## [0.9.1] - 2026-12-11

### Changed

- masc requires mach 8 (`mach = "^8"`). Dependencies are pinned in `mach.toml` by `pin`, as mach 8 reads them, in place of gitlinks. masc takes mink `^0.10.4`, its mach 8 release, and pins std 10.8.3, yaml 0.1.1, deflate 0.1.3, zstd 0.1.1 and crypto 0.30.2, with json 0.1.2 in `gen/`. mach 7 users keep 0.8.2, since 7.17 skips a release whose range excludes it. 0.9.1 carries 0.9.0's changes, since 0.9.0 was never published (mach#5311).

## [0.9.0] - 2026-12-11

### Changed

- Breaking: a chosen register operand of an inline block is settled at the largest part of its offered class an instruction admits, before it falls back to memory. Examples are xmm in place of ymm, xmm0 to xmm15 of the 32, and the EVEX mask registers k1 to k7. A register constraint is now a class plus a range of its members, `inline.Registers{class, first, count, excluded}`, so `Constraint.class: u16` becomes `Constraint.register: Registers`. `inline.whole(class)` builds a whole-class constraint, and `inline.holds(ctx, m, reg)` says whether a register lies within one. A consumer places each operand within the part it was settled at (#783).

## [0.8.2] - 2026-12-11

### Changed

- masc takes mink `^0.10.3`, and dependencies move to their releases that admit mach 8: std 10.8.3, crypto 0.30.2, deflate 0.1.3, json 0.1.2, yaml 0.1.1 and zstd 0.1.1.

### Fixed

- COFF and Mach-O objects write their symbol tables in a canonical order set from the symbols' own facts, not from the order labels were made, so a listing reassembles to the same bytes as the object it came from (#770).
- At a tail call through a call model, the constant-time walk applies the callee's model as it does at a call, so a function that tail-calls a trusted callee and declares a public result is no longer refused for the dead registers at the jump (#786).

## [0.8.1] - 2026-12-11

### Changed

- The compiler range admits mach 8. masc takes mink `^0.10.2`.

### Fixed

- Every registered instruction set is held to the eight modes a mode state holds, so a ninth mode fails the registry's tests in place of being read past its arrays, and the loops that skipped modes past the eighth are gone (#743).
- A COFF disassembly restates a literal comdat the COFF split made as the `.strings N` or `.constants N` that makes it, with its labels, so its `.Lc` symbols survive reassembly and the text reaches a fixpoint (#771).
- An instruction the disassembler cannot read back is written by the dialect's raw instruction directive (aarch64 `.inst`, RISC-V `.insn`) where one encodes back to its bytes, so it stays code and prints one per line after reassembly (#772).
- An inline statement the selection does not admit, written with names settled by their value, is refused for the requirement it lacks, not with the refusal of the last place its names were tried at (#777).

## [0.8.0] - 2026-12-10

### Added

- Listings and disassembly cover every object masc writes on ELF, COFF and Mach-O, and the text reads back to the same object. New format-neutral directives state what a listing used to drop (#764):
  - `.strings N` and `.constants N` enter the nameless section of merged strings or N-byte constants on every format.
  - `.copy name, identity` continues the current section as a copy of a merged definition.
  - `.addrsig [name, ...]` states the object's address significance. The builder owns it (`build.signify`, `build.addressed`), and a label carries it to every symbol it becomes, including a moved weak's default.
  - `.ct_begin` and `.ct_end` restate the constant-time ranges.
  - `.object "name"` names the object, so a COFF weak default reads back under the same name.
- Mach-O `.tbss`, and `.const_data` enters `__DATA_CONST,__const`. COFF gains the `n` (link-removed) section flag. `masc assemble` stamps the target's system and environment on the object (#764).

### Changed

- **Breaking:** `lgdt`, `lidt`, `sgdt` and `sidt` have one spelling at every code width, taking that width's addressing. `lgdtw`, `lgdtd`, `lidtw`, `lidtd`, `sgdtw`, `sgdtd`, `sidtw` and `sidtd` are removed (mach#5276).
- **Breaking:** far transfers are spelled by masc's own words: `jmp sel:off`, `call sel:off`, and `jmp far word|dword|qword [m]`. `ljmp` and `lcall` are removed. A form that exists only at another code width is refused naming the widths that have it (mach#5278).
- mink ^0.10.0.

### Fixed

- A listing comments an instruction written as `.byte` in the form it was built in, not the last form the speller tried, so no stray `{store}` marker appears (#767).

### Removed

- **Breaking:** the syntax axis. Every instruction set has one syntax, so nothing chooses between syntaxes any more (#774). These are gone:
  - the directives `.intel_syntax` and `.att_syntax`, which now read as unknown directives, and the syntax line a listing opened with
  - the `--syntax` flag on `assemble`, `listing`, `disassemble`, `inline` and `walk`, the `syntax` target fact and the `target.syntax` refusal
  - the `syntaxes` column of `masc isas`
  - `source.Edit.syntax`, `source.Edit.unsupported` and `source.syntax_of`, and the syntax that `.push` saved
  - `set.Set.syntaxes`, which becomes `syntax`, the set's one `*syntax.Syntax`, along with `syntax.Syntaxes`, `syntax.NO_SYNTAXES` and `syntax.find`
  - `syntax.Syntax.name` and `syntax.Syntax.register`, the register prefix no syntax wrote
  - the `syntax` field of `model.Options`, `listing.Options` and `disasm.Options`, along with `listing.DEFAULT` and the `NO_SYNTAX` refusals of the model, the builder, the listing and the disassembler
  - the builder's `trait.in_syntax` and `trait.syntax_of`, and the `syntax` field of `Fragment`, `Snapshot`, `Builder` and `Statement`
  - `tool.target.Request.syntax`, `Target.syntax` and `target.SYNTAX`

## [0.7.1] - 2026-12-10

### Fixed

- An x86 instruction that decodes but has no spelling that reads back to the same bytes, such as `c1 c1 01` (`rol ecx, 1` reads to the shorter `d1` row), is listed and disassembled as one `.byte` run over its full length with its spelling as a comment. Disassembly stays in step after it, where before one byte went out as data and the rest decoded wrongly, and mach's `--emit asm` listing of `std.compat.sha1` is no longer refused. Every release listing of mach's own build reassembles to the same instructions as its object (#759).
- A VEX, EVEX or XOP write of a vector register narrower than 512 bits states that it zeroes the register's upper bits, where it read as keeping them, and the APX zero-upper forms (`setzucc`, `imulzu`) state the same of their destination. Legacy SSE writes still keep the upper bits. A reader of these facts may now let the upper bits die, so a code generator can zero a ymm register with `vpxor xmm` (#727).

## [0.7.0] - 2026-12-10

### Changed

- **Breaking:** `config.Hooks` gains `held`, the registers a configuration state is held in (vstart, vl and vtype on riscv V), and `config.holds(hooks, file, set)` answers whether an implicit register set touches only them. A consumer can now tell a row whose only implicit effect is on the configuration state apart from one with other hidden effects, so it may share or move such rows by the ordinary dependence rules. The contract is target-neutral, so x86 MXCSR, aarch64 FPCR and SVE's vector length state theirs the same way. A consumer building `Hooks` must state `held` (#755).
- Builds against mink 0.9.0.

## [0.6.1] - 2026-12-10

### Fixed

- A reference to a label in a merged section was written as the section's symbol plus an addend. A PC-relative reference carries -4 in that addend, so a linker could not place it within the merged entry and refused the link. A label in a merged section is now named by its own local symbol, as GNU as does (#753).

### Changed

- Builds against mink 0.8.1.

## [0.6.0] - 2026-12-10

### Changed

- Depends on mink `^0.8.0` (PE delay-loaded imports, COFF merged literals, undefined-name refusal subjects), in masc and in gen. Nothing in masc's own surface changes, and the minor bump keeps masc's mink range in step with its consumers' flat resolution.

## [0.5.0] - 2026-12-10

### Changed

- masc builds on mink 0.7.0, which carries address significance as symbol flags and removes the address significance section kind. A consumer pinning masc pins mink `^0.7.0` with it.
- `gen` checks its riscv profile levels against mink's riscv family levels before it writes `src/isa/riscv/gen_extension.mach` (#749).

## [0.4.0] - 2026-12-09

### Changed

- Breaking: requires mink `^0.6.0` and builds against mink 0.6.0, where 0.3.0 required `^0.4.0`. masc's public surface carries mink types, `core.diagnostic`'s `mink.base.fail.Fail` and the build state's mink catalogs and model among them, so a dependent moves to mink 0.6 with masc (#745).
- Releases are `v*` tags on `main`, now the only long-lived branch, and CI and CD install the newest mach the `mach` range in `mach.toml` allows (#741, #742).

### Fixed

- The command line takes as many `--ext` values and mode flags as it is given or the registered sets declare, in storage sized to them, where it held them in fixed arrays of 64 extensions, 16 mode flags and 48 flags a command and refused past them with `cli.ext` or an internal failure. `cli.ext` is gone (#744).

## [0.3.0] - 2026-12-07

### Added

- Breaking: an effect states whether its row is a value, `Effect.purity` (`masc.core.effect.Purity`): `pure`, `impure` or `unstated`. A value's results are a function of its operands' values alone and it does nothing else, so a reader may move it, run it where the source did not, merge it with one of the same operands and drop it when its results are unread. Only `pure` grants that. `unstated` is the answer of a set whose data does not say, and grants nothing. The field is new in a record other repositories build and read (#737).
- Every SPIR-V row states it, from the new topic `gen/data/spirv/purity.txt`, by class, by extended set or by row, each line with its source: 358 rows are pure and 906 are not. A row that accesses memory, orders accesses or transfers control is never pure, and neither is one whose behaviour is undefined for some operand values, one that computes across invocations, as a derivative or a group operation, or one that reads a clock or a state another instruction changes. The generator refuses a row no line covers and a line that contradicts the row's accesses, order or control. The other sets state nothing yet (#737).

### Fixed

- The sources of 241 lines of `gen/data/spirv/accesses.txt` no longer say a row "computes from its operands' values", which was false of `OpReadClockKHR` and `OpIsHelperInvocationEXT` and is now stated in one place, the purity topic (#737).

## [0.2.5] - 2026-11-29

### Changed

- Requires mink `^0.4.0` and builds against mink 0.4.0, where 0.2.4 required `^0.3.0`.

## [0.2.4] - 2026-11-28

### Changed

- Requires mink `^0.3.0` and builds against mink 0.3.0, where 0.2.3 required `^0.2.0`.

### Fixed

- Inline assembly can name a scalar float or a narrow vector as the register operand of an SSE instruction, as in `movss {o}, {x}`, where every such name fell through to memory and a register-only operand was refused. The check that a row's register operand covers a class counted all 32 xmm registers, where the target holds only 16 below avx-512. It now counts the registers the target holds (#726).

## [0.2.3] - 2026-11-28

### Fixed

- The x86 table stated the destination of register-to-register `movss` and `movsd` as written whole, where the instruction keeps the bits above its result. A code generator reading the table took the destination's old value as dead, so mirl could place a reload feeding a lane insert in a live vector's register: a scalar float held in a stack slot and then written to lane 0 of a float vector came out with the vector's other lanes zeroed. Every earlier masc release has it. The generator now classifies every register operand it writes by what it leaves in the rest of its register: kept, which makes the operand read-write, zeroed, which the write states, or neither, which it refuses to generate. `extrq` and `insertq`, whose destination is also their source, are read-write as well, and so are the destinations of EVEX instructions that may merge under a mask (2683 rows) and of the 48 gathers. No aarch64, riscv, wasm or SPIR-V row changes, and every encoding is unchanged. A committed snapshot of every read-write row, checked by `mach test . -a masc` in CI, guards the table against a later regeneration (#723).

## [0.2.2] - 2026-11-27

### Changed

- Requires mink `^0.2.0` and builds against mink 0.2.0, where 0.2.1 required `^0.1.0`.

### Fixed

- masc builds for a host whose `usize` is 32 bits: `masc.walk`'s `NO_OFFSET` is `usize`'s own all-ones and `masc.isa.wasm.object` holds a reserved pool index as the `usize` it is (#719).

## [0.2.1] - 2026-11-27

### Changed

- The command line writes mach's output: each command ends in a result block on stdout naming its verb and subject (`assembled`, `disassembled`, `listed`, `verified`, or `failed` once its work began and was refused), with its fields beneath and zero fields left out (#714).
- `-v` logs each stage with its time and detail, and `-vv` lists the resolved target's facts beneath the target line. Each diagnostic block is followed by a blank line (#714).
- `-q` leaves out results and notes and keeps errors and warnings, and `-q` with `-v` is refused as `cli.flag_conflict`. `walk` takes `-v` and `-q` (#714).
- `isas` prints its sets as a table (#714).

## [0.2.0] - 2026-11-26

### Added

- `masc.isa.wasm.object.import_named` states a wasm import from a module and field the object's names already hold, so a caller that lends its names to the object, as mirl does, no longer passes a view into names that interning the module can move (#715).

### Changed

- Requires mach `^7`, the 7.0.0 release and later, where 0.1.0 also admitted `7.0.0-rc.1`.

## [0.1.0] - 2026-11-23

### Added

- Initial release of `masc`, the multi-architecture assembler and CLI for Mach 7 targeting `x86_64`, `x86`, `aarch64`, `riscv64`, `riscv32`, WebAssembly (binary and WAT text format), and SPIR-V, with instruction-level emission, disassembly, and constant-time leakage analysis.
