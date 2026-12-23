[masc](../README.md) / **walk**

# masc.walk

walks over encoded code driven by instruction effects, such as the constant-time check

The directory's root module is [`masc.walk`](../walk.md).

| Module | |
| :--- | :--- |
| [`access`](access.md) | which touches of the instruction walked its access and within seeds name, and what a touch reads |
| [`address`](address.md) | the addresses the walk places: what a register forms, and the extent each access touches |
| [`api`](api.md) | what a caller of the walk states and what the walk answers |
| [`banks`](banks.md) | the secrecy of register banks and of the bytes a store takes from them |
| [`calls`](calls.md) | calls and jumps out: the model of a callee, and what it takes, publishes and leaves secret |
| [`control`](control.md) | the operands whose secrecy decides an instruction's time or where control goes |
| [`edges`](edges.md) | the successors of each instruction walked, and where the code is left |
| [`flow`](flow.md) |  |
| [`gates`](gates.md) | the instructions that enter a supervisor or a monitor, as the set states them per architecture (`set.Arch.gates`), which the walk takes for calls of a callee nothing checks |
| [`memory`](memory.md) | the extents of memory a point holds as secret or public |
| [`model`](model.md) | the state of one walk and the records its parts pass between them |
| [`modes`](modes.md) |  |
| [`numbers`](numbers.md) | the numbers the walk knows registers hold |
| [`pointers`](pointers.md) | what the walk knows of where a register or a stored pointer points |
| [`points`](points.md) | the state at one point of the code: its secret rows and entries, joined and compared |
| [`publication`](publication.md) | what declassification makes public |
| [`registers`](registers.md) | the secrecy and known values of registers, their rows and their banks |
| [`scan`](scan.md) |  |
| [`seeds`](seeds.md) | the statements a caller seeds, checked and held where they apply |
| [`storage`](storage.md) |  |
| [`streaming`](streaming.md) |  |
| [`transfer`](transfer.md) | the effect of one instruction on the state at its point |
| [`validate`](validate.md) | the caller's statements indexed by entry and offset, refused where they cannot hold |

