[masc](../README.md) / [walk](README.md) / **flow**

# masc.walk.flow

Source: [`src/walk/flow.mach`](../../../src/walk/flow.mach)

| Functions | |
| :--- | :--- |
| [`reach`](#reach) | the state `p` reaching the instruction at `to` from the one at `from`, NO_OFFSET for the entry: its point made or merged into, and `to` queued when it changed |
| [`dequeue`](#dequeue) | the lowest instruction start queued, taken off the queue, none when none is |
| [`falls_into`](#falls_into) | `p`, the state the instruction at `at` leaves, falling into the next at `to`: merged into its point where it has one, else carried into it in place as the next of the run, the run reached again where another instruction fell into it before |
| [`stays`](#stays) | the walk answered unread at `at` for an operand stack that does not balance (`UNBALANCED`) |
| [`goes`](#goes) | `p` reaching `to` from the instruction at `at`, unread when control joins there at another height of the stack |

---

## Functions

### reach

```mach
pub fun reach(w: *Walk, p: *Point, from: usize, to: usize) res[bool, std.allocator.Error]
```

the state `p` reaching the instruction at `to` from the one at `from`, NO_OFFSET for the entry: its point made or
merged into, and `to` queued when it changed. an instruction a run fell into gets a point of its own, and the run is
walked again to bring what falls into it there. an extent held off a version the code back to `to` makes again is
carried known only to lie off that version's value (`renewed`)

| Parameter | |
| :--- | :--- |
| **returns** | false when the point at `to` holds an operand stack of another height than `p` |

### dequeue

```mach
pub fun dequeue(w: *Walk) opt[usize]
```

the lowest instruction start queued, taken off the queue, none when none is

### falls_into

```mach
pub fun falls_into(w: *Walk, p: *Point, at: usize, to: usize) res[opt[Verdict], std.allocator.Error]
```

`p`, the state the instruction at `at` leaves, falling into the next at `to`: merged into its point where it has
one, else carried into it in place as the next of the run, the run reached again where another instruction fell
into it before

### stays

```mach
pub fun stays(at: usize) res[opt[Verdict], std.allocator.Error]
```

the walk answered unread at `at` for an operand stack that does not balance (`UNBALANCED`)

### goes

```mach
pub fun goes(w: *Walk, p: *Point, at: usize, to: usize) res[opt[Verdict], std.allocator.Error]
```

`p` reaching `to` from the instruction at `at`, unread when control joins there at another height of the stack

