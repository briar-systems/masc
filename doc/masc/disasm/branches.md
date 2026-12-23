[masc](../README.md) / [disasm](README.md) / **branches**

# masc.disasm.branches

the branches of a disassembly the assembler lays out from their shortest rows, and which of them it grows by itself

an assembler starts every branch in its shortest row and grows the ones whose targets stay out of reach
(`masc.build.layout`), so a branch written bare reads back to the length the object holds only when that growth
reaches it. the object may hold it longer, as its assembler was asked to, or laid the code out another way. whether it
grows turns on every other branch between it and its target, each of which may be shorter too, so the layout is run
once over a section's branches before its text is written, and a branch it leaves short is written by the marker or
the narrower selection that keeps it long. the ones that grow still do once the others are kept long, since that only
moves targets away.

Source: [`src/disasm/branches.mach`](../../../src/disasm/branches.mach)

| Functions | |
| :--- | :--- |
| [`branch_noted`](#branch_noted) | the instruction of the first step in `section` of `size` bytes added to the branches when the assembler starts it in a shorter row |
| [`branches_grown`](#branches_grown) | which of the branches from the `first` on, those of one section in place order, the assembler grows to the length the object holds, laying them out as it does: each short until its target is out of its reach, over again until none grows |

---

## Functions

### branch_noted

```mach
pub fun branch_noted(d: *Disasm, section: u32, size: u64) err[mink.base.fail.Fail]
```

the instruction of the first step in `section` of `size` bytes added to the branches when the assembler starts it in a
shorter row

### branches_grown

```mach
pub fun branches_grown(d: *Disasm, first: usize) err[mink.base.fail.Fail]
```

which of the branches from the `first` on, those of one section in place order, the assembler grows to the length the
object holds, laying them out as it does: each short until its target is out of its reach, over again until none grows

