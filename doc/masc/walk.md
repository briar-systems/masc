[masc](README.md) / **walk**

# masc.walk

walks over encoded code driven by instruction effects, such as the constant-time check

Source: [`src/walk.mach`](../../src/walk.mach)

Uses types from [`masc.core.state`](core/state.md).

| Functions | |
| :--- | :--- |
| [`check`](#check) | the constant-time walk of `code` under the context the function runs under, from the secrets the caller seeds, public again only at the declassify points `public` states, NO_DECLASSIFIED for none, and each call walked through the model `calls` states at its offset, NO_CALLS for none, the conservative rule standing where none does, and each return and tail call held to leave no secret in a public piece of the function's own `results`, NO_RESULTS for none, a tail call through a model as its callee leaves them |
| [`check_timed`](#check_timed) | the walk `check` takes, with each row's timing classified under `timing`, a context holding the timing promises the caller assumes, while decoding, footprints, the stack row and the architecture stay under `ctx`, the build's own |

---

## Functions

### check

```mach
pub fun check(a: *std.allocator.Allocator, code: *Code, ctx: *masc.core.state.Context, secrets: *Secrets, public: *Declassified, calls: *Calls, results: *Results) res[Verdict, std.allocator.Error]
```

the constant-time walk of `code` under the context the function runs under, from the secrets the caller seeds,
public again only at the declassify points `public` states, NO_DECLASSIFIED for none, and each call walked through
the model `calls` states at its offset, NO_CALLS for none, the conservative rule standing where none does, and each
return and tail call held to leave no secret in a public piece of the function's own `results`, NO_RESULTS for none,
a tail call through a model as its callee leaves them. a
set whose timing is `none` is refused before any walk, worded UNCLASSIFIED, and one whose timing is not guaranteed
is walked asking no row's latency, code it clears answered unguaranteed. code of a typed stream is read once in its
own order first, observed on the context's stream, which it leaves as reading the function's body leaves it, and is
answered unread when its set classifies its rows' timing, as no class states inputs among the values a row pops

| Parameter | |
| :--- | :--- |
| **returns** | the verdict, or the allocator's refusal of the walk's storage |

### check_timed

```mach
pub fun check_timed(a: *std.allocator.Allocator, code: *Code, ctx: *masc.core.state.Context, timing: *masc.core.state.Context, secrets: *Secrets, public: *Declassified, calls: *Calls, results: *Results) res[Verdict, std.allocator.Error]
```

the walk `check` takes, with each row's timing classified under `timing`, a context holding the timing promises the
caller assumes, while decoding, footprints, the stack row and the architecture stay under `ctx`, the build's own

| Parameter | |
| :--- | :--- |
| **returns** | the verdict, or the allocator's refusal of the walk's storage |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `Extent` | `rec` | [`masc.walk.api.Extent`](walk/api.md#extent) | a memory extent from a register's value or a symbol's address plus an offset |
| `Global` | `rec` | [`masc.walk.api.Global`](walk/api.md#global) | the bytes of a global, off a symbol's address |
| `Entry` | `rec` | [`masc.walk.api.Entry`](walk/api.md#entry) | an entry of one of a typed stream's index spaces, as a wasm function's param is a local |
| `Slot` | `rec` | [`masc.walk.api.Slot`](walk/api.md#slot) | a frame slot: an extent off the value its base register holds where an instruction starts, as a spill slot off sp or fp once the prologue has moved them, or off the aligned origin |
| `Origin` | `tag` | [`masc.walk.api.Origin`](walk/api.md#origin) | which value a frame statement's offset is added to |
| `Aligned` | `rec` | [`masc.walk.api.Aligned`](walk/api.md#aligned) | the producer's statement that the frame realigns the stack pointer: the value the stack pointer holds at `offset` from its value on entry, rounded down to a multiple of `align`, the aligned origin |
| `Seed` | `tag` | [`masc.walk.api.Seed`](walk/api.md#seed) | where a secret is when the code starts, or for a frame slot from where its instruction starts, or from where an instruction leaves one, or whether one is in what an access reads |
| `Piece` | `rec` | [`masc.walk.api.Piece`](walk/api.md#piece) | the bytes of a register's value that may hold a secret, as a statement of a piece of an argument or a result names them |
| `Pieces` | `rec` | [`masc.walk.api.Pieces`](walk/api.md#pieces) | pieces as a pointer to the caller's rows and a count |
| `NO_PIECES` | `val` | [`masc.walk.api.NO_PIECES`](walk/api.md#constants) | no piece |
| `Pointer` | `rec` | [`masc.walk.api.Pointer`](walk/api.md#pointer) | the producer's statement that an instruction loads a pointer of a type that states its pointee's secrecy, as an inline block's `mov rax, {s}` loads the value of a `*^u64` local |
| `Within` | `rec` | [`masc.walk.api.Within`](walk/api.md#within) | the producer's statement that every byte one memory access of an instruction reaches lies within a range of the function's own frame, as each access of a loop a copy or fill of a frame slot was made into reaches the range the copy or fill moved, which the walk cannot place from the address an index moves |
| `Private` | `rec` | [`masc.walk.api.Private`](walk/api.md#private) | the producer's statement that bytes of the function's own frame are private: its own slot whose address never escapes, so a pointer from outside the function, a callee or memory the walk does not place never reaches it |
| `Local` | `rec` | [`masc.walk.api.Local`](walk/api.md#local) | the producer's statement of a frame local whose address escapes: its own slot, one object, named off the stack pointer's value on entry as the walk names every frame slot, or in code of a typed stream off its frame base |
| `Accessor` | `tag` | [`masc.walk.api.Accessor`](walk/api.md#accessor) | which memory access of an instruction an access seed names |
| `Access` | `rec` | [`masc.walk.api.Access`](walk/api.md#access) | the producer's statement of what one memory access of an instruction reads, as its secrecy types state a load through a pointer |
| `Written` | `rec` | [`masc.walk.api.Written`](walk/api.md#written) | the producer's statement that an instruction leaves a secret, whatever it reads, as a call of a callee given nothing secret returns one, or a load the walk places reads one no extent holds |
| `Secrets` | `rec` | [`masc.walk.api.Secrets`](walk/api.md#secrets) | seeds as a pointer to the caller's rows and a count |
| `Place` | `tag` | [`masc.walk.api.Place`](walk/api.md#place) | what a declassify point makes public |
| `Side` | `tag` | [`masc.walk.api.Side`](walk/api.md#side) | which side of its instruction a declassify point is on |
| `Declassify` | `rec` | [`masc.walk.api.Declassify`](walk/api.md#declassify) | where a value becomes public: a declassify point, which removes the secret from one value at one place and never makes a row's timing independent of its inputs |
| `Declassified` | `rec` | [`masc.walk.api.Declassified`](walk/api.md#declassified) | declassify points as a pointer to the caller's rows and a count, in any order, more than one at an offset allowed |
| `NO_DECLASSIFIED` | `val` | [`masc.walk.api.NO_DECLASSIFIED`](walk/api.md#constants) | no declassify point |
| `Registers` | `rec` | [`masc.walk.api.Registers`](walk/api.md#registers) | registers as a pointer to the caller's ids and a count |
| `NO_REGISTERS` | `val` | [`masc.walk.api.NO_REGISTERS`](walk/api.md#constants) | no register |
| `Extents` | `rec` | [`masc.walk.api.Extents`](walk/api.md#extents) | extents as a pointer to the caller's rows and a count, each off the value its base register or local holds where the call starts, as a frame slot off sp or fp, or off no register for an address |
| `NO_EXTENTS` | `val` | [`masc.walk.api.NO_EXTENTS`](walk/api.md#constants) | no extent |
| `Call` | `rec` | [`masc.walk.api.Call`](walk/api.md#call) | what the caller states of the callee of one call site, a trusted claim the walk reads in place of the callee it does not see |
| `Result` | `rec` | [`masc.walk.api.Result`](walk/api.md#result) | a piece of a result a function's declaration states, left in a register at its return |
| `Results` | `rec` | [`masc.walk.api.Results`](walk/api.md#results) | result pieces as a pointer to the caller's rows and a count, and the bytes of a result returned by reference the declaration states public |
| `NO_RESULTS` | `val` | [`masc.walk.api.NO_RESULTS`](walk/api.md#constants) | no result piece stated, so a call's results take the join and a return is held to nothing |
| `Calls` | `rec` | [`masc.walk.api.Calls`](walk/api.md#calls) | call models as a pointer to the caller's rows and a count, in any order, one at an offset |
| `NO_CALLS` | `val` | [`masc.walk.api.NO_CALLS`](walk/api.md#constants) | no call model, so every call leaves every register and every address secret when anything is |
| `Site` | `rec` | [`masc.walk.api.Site`](walk/api.md#site) | a symbolic operand of the code the caller encoded, the fixup its builder left there, which the walk places a symbol's address by |
| `Sites` | `rec` | [`masc.walk.api.Sites`](walk/api.md#sites) | sites as a pointer to the caller's rows and a count, in ascending order of offset |
| `NO_SITES` | `val` | [`masc.walk.api.NO_SITES`](walk/api.md#constants) | no site, so no address is placed by a symbol |
| `Code` | `rec` | [`masc.walk.api.Code`](walk/api.md#code) | encoded code of one function, the bytes the caller encoded |
| `Finding` | `rec` | [`masc.walk.api.Finding`](walk/api.md#finding) | a secret the walk found where constant-time code may hold none |
| `Unread` | `rec` | [`masc.walk.api.Unread`](walk/api.md#unread) | code the walk could not follow |
| `Verdict` | `tag` | [`masc.walk.api.Verdict`](walk/api.md#verdict) | what the walk finds of a function |
| `UNDECODED` | `val` | [`masc.walk.api.UNDECODED`](walk/api.md#constants) |  |
| `UNDECIDED` | `val` | [`masc.walk.api.UNDECIDED`](walk/api.md#constants) |  |
| `NOWHERE` | `val` | [`masc.walk.api.NOWHERE`](walk/api.md#constants) |  |
| `INDIRECT` | `val` | [`masc.walk.api.INDIRECT`](walk/api.md#constants) |  |
| `UNSEEDABLE` | `val` | [`masc.walk.api.UNSEEDABLE`](walk/api.md#constants) |  |
| `UNTYPED` | `val` | [`masc.walk.api.UNTYPED`](walk/api.md#constants) |  |
| `UNBALANCED` | `val` | [`masc.walk.api.UNBALANCED`](walk/api.md#constants) |  |
| `UNSTRUCTURED` | `val` | [`masc.walk.api.UNSTRUCTURED`](walk/api.md#constants) |  |
| `TIMED` | `val` | [`masc.walk.api.TIMED`](walk/api.md#constants) |  |
| `MISPLACED` | `val` | [`masc.walk.api.MISPLACED`](walk/api.md#constants) |  |
| `UNTOUCHED` | `val` | [`masc.walk.api.UNTOUCHED`](walk/api.md#constants) |  |
| `UNCALLED` | `val` | [`masc.walk.api.UNCALLED`](walk/api.md#constants) |  |
| `UNANCHORED` | `val` | [`masc.walk.api.UNANCHORED`](walk/api.md#constants) |  |
| `UNWRITTEN` | `val` | [`masc.walk.api.UNWRITTEN`](walk/api.md#constants) |  |
| `UNACCEPTED` | `val` | [`masc.walk.api.UNACCEPTED`](walk/api.md#constants) |  |
| `UNPOPPED` | `val` | [`masc.walk.api.UNPOPPED`](walk/api.md#constants) |  |
| `UNACCESSED` | `val` | [`masc.walk.api.UNACCESSED`](walk/api.md#constants) |  |
| `UNSITED` | `val` | [`masc.walk.api.UNSITED`](walk/api.md#constants) |  |

