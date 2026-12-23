[masc](../README.md) / [disasm](README.md) / **scopes**

# masc.disasm.scopes

the scopes a disassembly enters and leaves to state what the object's selection does not admit

Source: [`src/disasm/scopes.mach`](../../../src/disasm/scopes.mach)

Uses types from [`masc.core.state`](../core/state.md).

| Functions | |
| :--- | :--- |
| [`enter`](#enter) | the directives that move from the scope in force to scope `to` written, and `to` made the scope tried: the scope in force ended by the dialect's pop or else by the lift of each of its narrowings, `to`'s basis restated where the text is then under another, and `to` entered after a push |
| [`leave`](#leave) | the text moved back under the object's selection, or under the basis it is under once the scope in force ends in a dialect with no restatement, which nothing then takes back what a statement widened the selection by |
| [`scoped`](#scoped) | `what` at `at` written under the first scope it reads back under, answering how many bytes it takes, 0 when it reads back under none, with the output as it was: under the modes in force, or else with one mode at another value set by the dialect's directive of it, as a relaxed object's call reads back only after `.option relax` |
| [`scopes`](#scopes) | the scopes made: the object's, then each combination of the dialect's narrowings that take something from the object's selection and whose end the text can state, by the stack or by a lift the object's selection holds, one narrowing alone before two together, of the first MAX_COMBINED of them and up to MAX_SCOPES, a combination that makes the selection another one made already left out |
| [`mark_bases`](#mark_bases) | the basis of each code mark: the object's when the mark names no selection, the object's own or one of its narrowings, the basis whose scope makes the selection it names, else a basis of that selection, made the first time one names it, refused when the set's selection syntax does not read it or the object's register file and state do not hold it |

---

## Functions

### enter

```mach
pub fun enter(d: *Disasm, to: usize)
```

the directives that move from the scope in force to scope `to` written, and `to` made the scope tried: the scope in
force ended by the dialect's pop or else by the lift of each of its narrowings, `to`'s basis restated where the text
is then under another, and `to` entered after a push

### leave

```mach
pub fun leave(d: *Disasm)
```

the text moved back under the object's selection, or under the basis it is under once the scope in force ends in a
dialect with no restatement, which nothing then takes back what a statement widened the selection by

### scoped

```mach
pub fun scoped(d: *Disasm, what: Attempt, section: u32, data: *u8, len: usize, at: u64, limit: u64) res[u64, mink.base.fail.Fail]
```

`what` at `at` written under the first scope it reads back under, answering how many bytes it takes, 0 when it reads
back under none, with the output as it was: under the modes in force, or else with one mode at another value set by
the dialect's directive of it, as a relaxed object's call reads back only after `.option relax`

### scopes

```mach
pub fun scopes(d: *Disasm, available: *masc.core.state.Context) err[mink.base.fail.Fail]
```

the scopes made: the object's, then each combination of the dialect's narrowings that take something from the object's
selection and whose end the text can state, by the stack or by a lift the object's selection holds, one narrowing
alone before two together, of the first MAX_COMBINED of them and up to MAX_SCOPES, a combination that makes the
selection another one made already left out

### mark_bases

```mach
pub fun mark_bases(d: *Disasm) err[mink.base.fail.Fail]
```

the basis of each code mark: the object's when the mark names no selection, the object's own or one of its
narrowings, the basis whose scope makes the selection it names, else a basis of that selection, made the first time
one names it, refused when the set's selection syntax does not read it or
the object's register file and state do not hold it

