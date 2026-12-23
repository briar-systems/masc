[masc](../README.md) / **emit**

# masc.emit

the instruction-level api: code emitted one instruction at a time by row and operands

mirl hands masc its code through this api, in memory, into the sections of
a `masc.build` builder, which hands back mink's neutral object. an opcode is
a row of the set's catalog, reached by its generated handle or its key. the
caller fills an instruction, its row and its operand values in the row's
order, and `put` or `sequence` checks it as it is written, so a refusal
writes nothing. a symbolic operand names a label of the builder and becomes
a fixup there.

an instruction is written alone or as one sequence. a sequence is written
all or none, and when it holds a symbol in the form its relocations fix, so
a pair one relocation covers, as risc-v's call, is a sequence: the builder
refuses the pair's first instruction alone, and attaches the marker the
set's span states, so a pair built here writes what the set's pseudo
instruction writes. labels, sections, alignment and data are the builder's
own calls.

the listing of what was emitted is `masc.emit.listing`'s. nothing here
names an architecture.

The directory's root module is [`masc.emit`](../emit.md).

| Module | |
| :--- | :--- |
| [`cfi`](cfi.md) | call frame facts as calls on the builder, by masc register and by offsets that may scale |
| [`line`](line.md) | the line facts of an object: a file table and one location per run of instructions, as calls on the builder |
| [`listing`](listing.md) | the builder's listing: source text printed from its statement record, which assembles alone to the same object |
| [`seh`](seh.md) | windows unwind codes as call frame facts on the builder, and the builder's frames as those codes |

