[masc](../README.md) / [core](README.md) / **config**

# masc.core.config

processor configuration state: what an instruction sets at run time that later instructions' operands read

configuration state is not execution state (`masc.core.state`). execution
state decides which rows are legal and how bytes decode, and code switches
it by a directive or a mode change the assembler sees. configuration state
is set by an instruction at run time and decides only how many registers
an operand covers, as risc-v's vsetvli sets vtype and every vector
instruction after it covers the register groups its sew and lmul make, or
x86's vzeroupper leaves the upper halves of the vector registers clean, and
the role an operand's role rules give it (`effect.RoleRule`), as a risc-v
vector destination is only written under a tail agnostic vtype. so
the allocator reads it and the codec never does.

the state is opaque to everyone but the set: bits only the set's hooks read,
which parse and print it, say what groups a row's operands form under it,
and say which rows establish it and to what. a set whose operands never
turn on such state, as aarch64, whose sve predicates are operands and set no
state, registers no hooks.

the hooks name the registers the state is held in (`Hooks.held`), as risc-v's
vstart, vl and vtype. the rows state them as implicit reads and writes like
any other register: every row whose operands the state decides reads them
and a row that establishes it writes them. so a reader that knows the state
an instruction runs under knows what those reads hold, the state itself, and
two instructions of one row under one state read the same there (`holds`).
any implicit configuration a set carries states its registers so, as x86's
mxcsr rounding and denormal controls, aarch64's fpcr or sve's vector length
would once a set models them as state.

Source: [`src/core/config.mach`](../../../src/core/config.mach)

Uses types from [`masc.core.constraint`](constraint.md), [`masc.core.effect`](effect.md), [`masc.core.operand`](operand.md), [`masc.core.query`](query.md), [`masc.core.register`](register.md), [`masc.core.row`](row.md), [`masc.core.state`](state.md).

| Type | | |
| :--- | :--- | :--- |
| [`State`](#state) | `rec` | a configuration state, in bits only the set's hooks read, as risc-v's vtype encoding |
| [`Parsed`](#parsed) | `rec` | a state read from text, and how many bytes of the text it covers |
| [`Established`](#established) | `tag` | what an instruction does to the configuration state |
| [`Hooks`](#hooks) | `rec` | how a set reads, writes and applies its configuration state |
| [`Held`](#held) | `rec` | the registers a configuration state is held in |
| [`Configured`](#configured) | `rec` | a query's configuration: the set's hooks and the state in force, none when the query is not told it |

| Functions | |
| :--- | :--- |
| [`holds`](#holds) | whether every register of `set`, a set of the rows of `file`, is one the state of `hooks` is held in, so an instruction that reads or writes only those beside its operands touches nothing but its configuration |
| [`grouping`](#grouping) | how many registers each operand of row `r` covers under configuration `c` and the context `ctx`: the row's own grouping where no operand turns on state, else the hooks' under the state in force |
| [`role`](#role) | the role of operand `at` of an instruction of row `r` holding operand values `values` under configuration `c`: the role of the row's role rule of that operand that holds (`query.role`), else the operand's own |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNKNOWN` | `Configured` | `Configured{...}` | the configuration of a query that knows no state, or of a set with none |

## Types

### State

```mach
pub rec State {
    bits: u64;
}
```

a configuration state, in bits only the set's hooks read, as risc-v's vtype encoding

### Parsed

```mach
pub rec Parsed {
    state: State;
    len:   usize;
}
```

a state read from text, and how many bytes of the text it covers

### Established

```mach
pub tag Established: u8 {
    keeps;
    sets:      State;
    undecided: masc.core.query.Undecided;
}
```

what an instruction does to the configuration state

| Case | Payload | |
| :--- | :--- | :--- |
| `keeps` |  | it leaves it as it was |
| `sets` | `State` | it sets it to this state, as vsetvli to the vtype its immediate encodes, or a fault-only-first load to the vtype in force and a length no operand value states |
| `undecided` | `masc.core.query.Undecided` | it sets it to a state its operand values decide and do not yet, as vsetvl to the vtype a register holds |

### Hooks

```mach
pub rec Hooks {
    name:      str;
    held:      Held;
    parse:     fun(View) opt[Parsed];
    print:     fun(State, *std.collections.vector.Vector[u8]) err[std.allocator.Error];
    grouping:  fun(State, *masc.core.row.Row, *masc.core.state.Context) masc.core.constraint.Grouped;
    establish: fun(*masc.core.row.Row, masc.core.operand.Values, opt[State]) Established;
    counted:   fun(State, *masc.core.row.Row, masc.core.operand.Values, *masc.core.state.Context) opt[u64];
    preserved: bool;
}
```

how a set reads, writes and applies its configuration state

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what the state is called, as `vtype` |
| `held` | `Held` | the registers the state is held in, which rows read and write as implicit registers |
| `parse` | `fun(View) opt[Parsed]` | the state the text starts with in the set's syntax, none when it starts with none |
| `print` | `fun(State, *std.collections.vector.Vector[u8]) err[std.allocator.Error]` | the state spelled onto the output in the set's syntax, refused when the bits encode no state |
| `grouping` | `fun(State, *masc.core.row.Row, *masc.core.state.Context) masc.core.constraint.Grouped` | how many registers each operand of a row covers under the state and the context, which states the implementation bounds, refused as constraint.Grouped.state for bits that encode none |
| `establish` | `fun(*masc.core.row.Row, masc.core.operand.Values, opt[State]) Established` | what an instruction of a row holding operand values does to the state in force, none when that is not known |
| `counted` | `fun(State, *masc.core.row.Row, masc.core.operand.Values, *masc.core.state.Context) opt[u64]` | how many elements, each its access's element, every access of a row holding operand values covers under the state and the context, which states the implementation bounds, where the state fixes that count exactly and every element is touched, as an unmasked risc-v unit-stride load under a vl that vsetivli set to a count at most the least vlmax. none for any other, whose accesses a reader sizes as it would unknown |
| `preserved` | `bool` | whether a callee preserves the state across a call, as risc-v's psabi preserves neither vl nor vtype |

### Held

```mach
pub rec Held {
    at:  *masc.core.register.Id;
    len: u32;
}
```

the registers a configuration state is held in

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*masc.core.register.Id` | the first, by identity |
| `len` | `u32` | how many there are |

### Configured

```mach
pub rec Configured {
    hooks: *Hooks;
    state: opt[State];
}
```

a query's configuration: the set's hooks and the state in force, none when the query is not told it

| Field | Type | |
| :--- | :--- | :--- |
| `hooks` | `*Hooks` | the set's hooks, nil for a set with no configuration state |
| `state` | `opt[State]` | the state in force where the instruction runs, none when it is not known |

## Functions

### holds

```mach
pub fun holds(hooks: *Hooks, file: *masc.core.register.File, set: masc.core.effect.Set) bool
```

whether every register of `set`, a set of the rows of `file`, is one the state of `hooks` is held in, so an
instruction that reads or writes only those beside its operands touches nothing but its configuration

### grouping

```mach
pub fun grouping(c: Configured, r: *masc.core.row.Row, ctx: *masc.core.state.Context) masc.core.query.Answer[masc.core.constraint.Grouping]
```

how many registers each operand of row `r` covers under configuration `c` and the context `ctx`: the row's own
grouping where no operand turns on state, else the hooks' under the state in force

| Parameter | |
| :--- | :--- |
| **returns** | the grouping, or why there is none: the operand whose groups turn on a state `c` does not hold, or the operand the state cannot form |

### role

```mach
pub fun role(file: *masc.core.register.File, c: Configured, r: *masc.core.row.Row, at: u8, values: masc.core.operand.Values) masc.core.query.Answer[masc.core.operand.Role]
```

the role of operand `at` of an instruction of row `r` holding operand values `values` under configuration `c`: the
role of the row's role rule of that operand that holds (`query.role`), else the operand's own. undecided when a rule
turns on a state `c` does not hold or an operand value not yet known, when the reader takes the operand's own role

