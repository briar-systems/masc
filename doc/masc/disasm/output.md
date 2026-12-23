[masc](../README.md) / [disasm](README.md) / **output**

# masc.disasm.output

the refusals a disassembly answers and the writing of its text

Source: [`src/disasm/output.mach`](../../../src/disasm/output.mach)

Uses types from [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`refused`](#refused) | the refusal worded `message` at `offset` in the section of index `section` |
| [`refusal`](#refusal) | the refusal worded `message` at `offset` in the section of index `section`, as an error |
| [`whole`](#whole) | the refusal worded `message` of the object as a whole |
| [`in_module`](#in_module) | the refusal worded `message` at `offset` in the bytes the format writes of the module |
| [`held`](#held) | whether the output took what was put on it |
| [`writer`](#writer) | a writer onto the output, under the view and modes of the text at the cursor |

---

## Functions

### refused

```mach
pub fun refused(message: str, section: u32, offset: u64) mink.base.fail.Fail
```

the refusal worded `message` at `offset` in the section of index `section`

### refusal

```mach
pub fun refusal(message: str, section: u32, offset: u64) err[mink.base.fail.Fail]
```

the refusal worded `message` at `offset` in the section of index `section`, as an error

### whole

```mach
pub fun whole(message: str) err[mink.base.fail.Fail]
```

the refusal worded `message` of the object as a whole

### in_module

```mach
pub fun in_module(message: str, offset: u64) err[mink.base.fail.Fail]
```

the refusal worded `message` at `offset` in the bytes the format writes of the module

### held

```mach
pub fun held(r: res[usize, std.allocator.Error]) bool
```

whether the output took what was put on it

### writer

```mach
pub fun writer(d: *Disasm) masc.core.syntax.Writer
```

a writer onto the output, under the view and modes of the text at the cursor

