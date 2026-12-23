[masc](../README.md) / [walk](README.md) / **storage**

# masc.walk.storage

Source: [`src/walk/storage.mach`](../../../src/walk/storage.mach)

| Functions | |
| :--- | :--- |
| [`on_stack`](#on_stack) | whether frame `f` places a register's value off the stack pointer's on entry |
| [`stacked`](#stacked) | whether frame `f` places a register's value off a frame origin, the stack pointer's value on entry or the aligned origin |
| [`framed_held`](#framed_held) | the frame extent at `offset` of `length` bytes from the value origin `o` names, as `takes_frame` accepted it |
| [`takes_frame`](#takes_frame) | whether a frame statement of `length` bytes from origin `o` is one the walk can take: off the stack pointer in machine code that has one, or in code of a typed stream off an entry its stream holds and that every earlier statement off an entry named too, which it notes as the frame's base |

---

## Functions

### on_stack

```mach
pub fun on_stack(w: *Walk, f: Frame) bool
```

whether frame `f` places a register's value off the stack pointer's on entry

### stacked

```mach
pub fun stacked(w: *Walk, f: Frame) bool
```

whether frame `f` places a register's value off a frame origin, the stack pointer's value on entry or the aligned origin

### framed_held

```mach
pub fun framed_held(w: *Walk, o: Origin, offset: i64, length: u64) Held
```

the frame extent at `offset` of `length` bytes from the value origin `o` names, as `takes_frame` accepted it

### takes_frame

```mach
pub fun takes_frame(w: *Walk, o: Origin, length: u64) bool
```

whether a frame statement of `length` bytes from origin `o` is one the walk can take: off the stack pointer in
machine code that has one, or in code of a typed stream off an entry its stream holds and that every earlier
statement off an entry named too, which it notes as the frame's base. a statement of no bytes is none

