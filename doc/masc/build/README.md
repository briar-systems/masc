[masc](../README.md) / **build**

# masc.build

the instruction-level builder: encodes into sections of a mink object, with labels, relaxation, relocations and its statement record

a builder holds the sections of one object over one registered set and a
selection. each section is a list of fragments, an instruction, data bytes,
a zero fill or an alignment, and its cursor is its end, so switching keeps
every section's place. labels are the handles a symbolic operand names, and
a label is local until it is exposed with a binding, a visibility and a kind.

the builder is one module per part, each below the ones that read it:
refusal, state, trait, section, label, frame, layout, emit, encode and
object. this module makes, finishes and reads a builder, and a consumer
imports each part for what that part declares.

every fragment is written under a context, the object's or another the
caller states over the same register file, narrower as a source dialect's
`.option norvc` keeps instructions full length or wider as `.option arch,
+zbb` admits what the object's selection lacks. its admission, its encoding,
its shortest form, its relaxation and its code fill are that context's. what
the object states as a whole is the object's: its architecture is entered by
the object's context, its selection traits are the object's selection's, and
a derived trait holds when the object's context or any context written under
admits it. a convention trait is the caller's abi row's, a fixed one the
architecture row's, and a source trait the source's or the set's default.

the surface a consumer builds against is frozen: `init`, `traits`, `make`,
`switch`, `label`, `define`, `expose`, `align`, `data`, `datum`, `finish`,
`take`, `Size`, the typed `Refusal`, `cfi` with its frame calls and
`ct_begin` and `ct_end`. it grows by new calls, never by changing these. masc
owns every byte count after relaxation, so a consumer reads `Size`, the
layout and the listing and never restates one.

the builder makes its object with itself and builds into it, so every name
it interns is a name of the object from the start and a finish copies none.
a caller that interned names first hands them over with `init_named` and
names a label by its handle with `label_of`. `finish` lends the object, which
the builder keeps reading names from for the listing, and `take` hands it
over once nothing more is read.

nothing here names an architecture or a format: the fill, the relaxations,
the compressions, the bindings and the markers are the set's, and sections,
symbols and relocations are mink's neutral rows.

The directory's root module is [`masc.build`](../build.md).

| Module | |
| :--- | :--- |
| [`emit`](emit.md) | the statements a section takes: instructions in their shortest admitted form, data, fills, alignment and values |
| [`encode`](encode.md) | the encoding of a settled layout: every fragment's bytes, the relocations it needs and the differences it measures |
| [`frame`](frame.md) | frames and constant-time ranges: the rules a function's frame follows and the ranges mink keeps, stated at statements |
| [`hint`](hint.md) | linker hints: the instructions a compiler built to be shortened together once a link knows their targets |
| [`label`](label.md) | labels: naming, stemming, defining, exposing and equating them, and the relocations a source states by hand |
| [`layout`](layout.md) | the layout: placing every fragment, folding fixups and growing forms by relaxation until the sections settle |
| [`object`](object.md) | mink's neutral object made from a settled builder: its sections, symbols, relocations, groups, frames and ranges |
| [`refusal`](refusal.md) | why the builder refused a call: the typed refusal and the wording of every defect it names |
| [`region`](region.md) | data regions: the ranges of a section that hold data among its code, each of a kind the format names |
| [`section`](section.md) | the builder's sections: opening, grouping, ordering and switching them, and the cursor each keeps |
| [`state`](state.md) | the builder's state: its sections, fragments, labels and records, and the reads every part of it shares |
| [`stats`](stats.md) | what a builder measures of its work when the caller asks |
| [`trait`](trait.md) | the traits an object states: what the source and its instructions say, and what the object's format is given at finish |

