[masc](../README.md) / **core**

# masc.core

| Module | |
| :--- | :--- |
| [`compress`](compress.md) | the compressions of an instruction set |
| [`config`](config.md) | processor configuration state: what an instruction sets at run time that later instructions' operands read |
| [`constraint`](constraint.md) | the register constraints of a row's operands |
| [`ct`](ct.md) | the constant-time class every row references, the set's timing, and the one refusal |
| [`diagnostic`](diagnostic.md) | the one diagnostic of text masc reads |
| [`dispatch`](dispatch.md) | a set's codec record and its decode dispatch, the shape every set's walks read |
| [`effect`](effect.md) | the effect record every row references |
| [`extension`](extension.md) | the extension catalog of an instruction set and the selections closed over it |
| [`field`](field.md) | the field-kind contract every instruction set fills in |
| [`fill`](fill.md) | the code fill of an instruction set: the no-op patterns that pad code to an alignment, and the order they fill a gap in |
| [`fixup`](fixup.md) | the fixups of an instruction set past its operands' own: how its fixup kinds bind to mink's relocation kinds, the kinds no format relocates, the kinds its data and its label differences take, the kinds whose relocation covers a sequence or carries a marker, and how an immediate's pc-relative kind folds into a number |
| [`footprint`](footprint.md) | the footprint of an instruction: every register, flag, access, order, stack change and transfer it makes, the one query an allocator asks |
| [`form`](form.md) | the encoding form of one instruction: the choices among encodings of one row's value that no extension decides |
| [`index`](index.md) | the sorted indexes every table that is looked up by name or number shares |
| [`inst`](inst.md) | the encoded instruction value: a row and its operand values |
| [`invert`](invert.md) | the inverse of each conditional branch row of an instruction set |
| [`layout`](layout.md) | where an operand's bits lie in a fixed-width unit, the facts a set states once per operand layout |
| [`mode`](mode.md) | assembler modes: how a set reads its source, apart from what it selects |
| [`operand`](operand.md) | the operand model every instruction set fills in |
| [`quantity`](quantity.md) | a quantity that scales with the implementation, the selection or the state code runs under, as the vector length or risc-v's xlen |
| [`query`](query.md) | the queries over a row's effect given its operand values: where control goes, how it orders memory, an operand's role, the registers it touches, a fixed register, an address's relation to a register |
| [`register`](register.md) | the register model every instruction set fills in |
| [`relax`](relax.md) | the relaxation rows of an instruction set |
| [`requirement`](requirement.md) | what a selection and the state code runs under must hold for something to exist |
| [`row`](row.md) | the row schema every instruction set fills in |
| [`section_key`](section_key.md) | which sections enter their key first |
| [`set`](set.md) | the registration record of an instruction set, and the registry shape |
| [`source`](source.md) | the facts of the source dialect of a set's targets, which every syntax of the set shares |
| [`state`](state.md) | execution state: the axes code runs under, and the context every reader takes |
| [`stating`](stating.md) | the instructions a set's builder reads as what they state of the object, never as code |
| [`stream`](stream.md) | the state a typed stream keeps across its instructions, and the spelling of its stack types |
| [`switch`](switch.md) | how code switches a state value itself, as data of each set |
| [`syntax`](syntax.md) | the syntax rows every instruction set fills in |
| [`trait`](trait.md) | how a set states the trait axes of its objects that it derives |
| [`unmet`](unmet.md) | what a context leaves unmet of a requirement, and the one wording of a requirement and of what it leaves unmet |

