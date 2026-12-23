[masc](../README.md) / [core](README.md) / **effect**

# masc.core.effect

the effect record every row references

what an instruction reads and writes beyond what its operands state.
registers by role are the row's operands and their roles, so they are not
restated here. every register is named by its row in the set's register
file, and register sets are bitsets over those rows, so a file of any size is
covered. flags are rows of the file's flags class, so a set with no flags
register states empty flag sets. a set with no register file at all, as
spir-v and wasm, states every set empty, and its operand stack types stay in
the set itself, since they are typed by the set's own type language. a value
an instruction of a typed stream pops is named by its depth from the top of
what it pops, 0 the top, plus one, so 0 names none and a machine row, which
pops nothing, states none.

Source: [`src/core/effect.mach`](../../../src/core/effect.mach)

Uses types from [`masc.core.operand`](operand.md), [`masc.core.quantity`](quantity.md), [`masc.core.register`](register.md).

| Type | | |
| :--- | :--- | :--- |
| [`Set`](#set) | `rec` | a set of a register file's rows as a static bitset, bit n of word n / 64 for row n, its length at most the words the file spans and an empty set nil |
| [`Flags`](#flags) | `rec` | flag rows an instruction reads and writes, each flag a row of the file's flags class |
| [`Typed`](#typed) | `rec` | the width of an access a typed stream's types decide, its element times its count, each read off the type an operand names or holds: the type an id of a type names, or the type of the value any other id names |
| [`Count`](#count) | `tag` | how many elements an access covers |
| [`Width`](#width) | `rec` | the bits an access covers, element times count |
| [`Indexed`](#indexed) | `rec` | a register an access's address adds to its base, and the factor its value is multiplied by |
| [`Index`](#index) | `tag` | the index an access's address adds, beside its base or the operand that is or holds its address |
| [`Access`](#access) | `rec` | a memory access the operands do not state whole: an access no memory operand names, an access through a pointer an operand holds, the access of a memory operand whose width is not constant, whose own width is then 0, or the access of a memory operand whose address further operands move, as the bit offset x86 bts reads from a register |
| [`Accesses`](#accesses) | `rec` | accesses as a pointer to static accesses and a count |
| [`Kinds`](#kinds) | `def` | the kinds of access an ordering orders, as bits |
| [`Ordering`](#ordering) | `rec` | what one bit pattern of an operand's value orders, where the encoding carries the ordering in a field an operand holds, as risc-v fence's pred and succ, an amo's aq and rl, and aarch64 dmb's option |
| [`Orderings`](#orderings) | `rec` | orderings as a pointer to static orderings and a count |
| [`Order`](#order) | `rec` | how an instruction orders the memory accesses around it beyond its own, as a fence, a barrier, or an atomic access's acquire and release |
| [`Transfer`](#transfer) | `def` | how an instruction transfers control |
| [`Transfers`](#transfers) | `def` | the kinds of transfer something makes, a set of facts rather than one of them ranked first: bit 1 \<\< t for each Transfer t it makes, NONE's never set, as a block that returns and on its way calls and traps holds RETURN, CALL and TRAP |
| [`Target`](#target) | `def` | where a jump or call goes |
| [`Test`](#test) | `tag` | a test of one operand's value, the one form every value-dependent effect states its rules in |
| [`Term`](#term) | `rec` | one operand's test |
| [`Terms`](#terms) | `rec` | terms as a pointer to static terms and a count |
| [`RoleRule`](#rolerule) | `rec` | a role an operand has in place of its row's when the instruction's operand values meet every term and the configuration state in force (`masc.core.config`) meets the state test |
| [`RoleRules`](#rolerules) | `rec` | role rules as a pointer to static rules and a count |
| [`Touched`](#touched) | `rec` | registers an instruction reads and writes |
| [`RegisterRule`](#registerrule) | `rec` | the registers an instruction reads and writes when its operand values meet every term, the sets that replace the row's own |
| [`RegisterRules`](#registerrules) | `rec` | register rules as a pointer to static rules and a count |
| [`Ruled`](#ruled) | `rec` | registers an instruction reads and writes that no operand names, decided by its operand values through its rules |
| [`Opaque`](#opaque) | `rec` | registers an instruction reads and writes that no operand names and no operand value decides, as an encoding a source states by its fields with no row's facts |
| [`Registers`](#registers) | `tag` | registers an instruction reads and writes that no operand names, as rsp of x86 push or the link register of aarch64 bl |
| [`Rule`](#rule) | `rec` | a transfer an instruction has when its operand values meet every term, the shape that replaces the row's own |
| [`Rules`](#rules) | `rec` | rules as a pointer to static rules and a count |
| [`Comparison`](#comparison) | `def` | how a conditional transfer's test compares the values of its two registers for the transfer to be taken, each as wide as the register: equal, not equal, less and not less as signed and as unsigned numbers |
| [`Compared`](#compared) | `rec` | the comparison a conditional transfer is taken by, of the values of registers its operands name alone, as risc-v bltu's `rs1 <u rs2` |
| [`Control`](#control) | `rec` | an instruction's control transfer |
| [`Delta`](#delta) | `rec` | a change to the stack pointer of bytes plus the value of an operand |
| [`Stack`](#stack) | `tag` | what an instruction does to the stack pointer, the register of the file flagged STACK, beyond what an operand naming it states, as an address writeback of aarch64 stp with sp as base states its own change |
| [`Place`](#place) | `tag` | the register a relation writes |
| [`Source`](#source) | `tag` | the register a relation reads the value it starts from |
| [`Addend`](#addend) | `tag` | what a relation adds to the value it starts from |
| [`Offset`](#offset) | `rec` | a register's value as another's plus a number: from, plus the addend shifted left by step times the value of the shift operand and negated when the encoding subtracts it, plus the constant, as risc-v addi, aarch64 sub sp, sp, #1, lsl #12 and x86 lea rbp, [rsp + 16] |
| [`Number`](#number) | `rec` | a register's value as a number an instruction builds from one immediate operand alone, with no register read and no address, as risc-v lui and aarch64 movz: the operand's value shifted left by step bits for each unit of the shift operand's value, or by step bits where there is none, inverted where the encoding writes the complement, as aarch64 movn, and sign-extended from bit extend - 1, as lui's 32-bit result is on rv64 |
| [`Combination`](#combination) | `def` | how a combined value is made of the register read and the immediate |
| [`Combined`](#combined) | `rec` | a register's value as another register's combined with an immediate by an operation that is no offset, so the written register holds a number only where the one read does: the immediate shifted left by step bits for each unit of the shift operand's value, combined with the register read, and the result sign-extended from bit extend - 1 |
| [`Same`](#same) | `rec` | a register's value that depends on nothing it reads when the two register operands name the same register, as integer lane equality (`pcmpeqb/w/d/q`, `vpcmpeqb/w/d/q`) writes all ones whatever the register held |
| [`Holds`](#holds) | `tag` | what a relation states the written register holds |
| [`Spread`](#spread) | `def` | how the bytes of a register written follow from the bits of what the instruction reads, each bit of the result one input bit or a constant, or one bit of each input combined bit by bit, so no carry or count reaches across bits |
| [`Bytes`](#bytes) | `rec` | a register written whose every bit is one bit of what the instruction reads, a constant, or bits of its inputs at one position combined bit by bit, so a reader can hold its secrecy per byte, as masc's walk does: a byte written depends only on the bytes the spread names, and on none for a constant one |
| [`Relation`](#relation) | `rec` | a value an instruction writes, stated as a function of the values it reads, so a reader can follow a register through code, as the walk follows the stack and frame pointers |
| [`Relations`](#relations) | `rec` | relations as a pointer to static relations and a count, each register written at most once |
| [`Affine`](#affine) | `rec` | a relation under operand values: the register written holds the register read plus `by`, in the low bits of the narrower of the two |
| [`Latency`](#latency) | `def` | how long an instruction takes, as a scheduler weighs it |
| [`Fixed`](#fixed) | `rec` | an operand that must be one register, as the cl count of an x86 variable shift or the rax and rdx of a one-operand multiply |
| [`Fixeds`](#fixeds) | `rec` | fixed operands as a pointer to static fixed operands and a count |
| [`ImplicitWrite`](#implicitwrite) | `rec` | a write of a register no operand names that states what it leaves, as an operand's write states it, where the row's encoding decides it: x86 vex vpcmpistrm writes xmm0 and zeroes the rest of its vector register, where legacy pcmpistrm keeps it |
| [`Written`](#written) | `rec` | a register an instruction writes and what the write leaves, the one shape of a write whoever states it: an operand by its operand's write, a register no operand names by its effect's (`ImplicitWrite`), else as its row states |
| [`Writes`](#writes) | `rec` | implicit writes as a pointer to static entries and a count, each row at most once |
| [`TypeRef`](#typeref) | `tag` | a type on a typed stream's operand stack, in the set's own type language (`masc.core.stream`) |
| [`Types`](#types-1) | `rec` | types as a pointer to static types and a count |
| [`Signature`](#signature) | `rec` | what an instruction of a typed stream takes from and leaves on its operand stack, deepest first, as wasm states an instruction's type |
| [`Values`](#values) | `rec` | the operands by which an instruction of a typed stream defines a value in static single assignment form, as spir-v's result id and result type, each by its index plus one, 0 for none, so a machine row states none |
| [`Entry`](#entry) | `rec` | an entry of one of a typed stream's index spaces that an instruction reads or writes through the operand naming it, as wasm local.get reads the local its operand names and global.set writes the global |
| [`Entries`](#entries) | `rec` | entries as a pointer to static entries and a count |
| [`Structure`](#structure) | `def` | what an instruction does to the structured blocks of a typed stream, whose branches name a block by how many blocks out from the innermost it is (DEPTH) |
| [`Purity`](#purity) | `tag` | whether an instruction is a value: its results a function of its operands' values alone, read from nothing else, and nothing else done, so a reader may move it anywhere its operands are defined, run it where the source did not, merge it with one of the same operands and drop it when its results are unread |
| [`Effect`](#effect) | `rec` | the effect of a row |

| Functions | |
| :--- | :--- |
| [`ordered`](#ordered) | whether `o` orders anything, or may for some operand value |
| [`joined`](#joined) | the order of `a` and `b` together, as a block of both orders: each kind either orders, and no operand of either, since the two name operands of different instructions, so semantics and scope that narrowed either are dropped and the kinds stand whole, which orders at least what each did |
| [`transfer_bit`](#transfer_bit) | the bit of transfer `t` in a set of transfers, none for NONE |
| [`makes`](#makes) | whether `set` holds transfer `t` |
| [`falls`](#falls) | whether control may go on to the next instruction after one of control `c`: it transfers nowhere, merges, calls or traps, each coming back, or its transfer is conditional |
| [`raises`](#raises) | whether a catch of a block open around an instruction of control `c` may take control from it: it throws, or it calls what may |
| [`opens`](#opens) | whether an instruction of structure `s` opens a block |
| [`write_of`](#write_of) | what the effect's write of the register at row `at` leaves, operand.AS_ROW when no entry states it |
| [`words`](#words) | the words a set over the rows of `file` spans |
| [`has`](#has) | whether `set`, over the rows of `file`, holds the register `reg` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_ROW` | `u32` | `0xFFFF_FFFF` | the register row that names no register |
| `NO_WORDS` | `Set` | `Set{...}` | the set of no rows |
| `NO_ACCESSES` | `Accesses` | `Accesses{...}` | no accesses, of a row whose operands state every one it makes |
| `NO_KINDS` | `Kinds` | `0` |  |
| `READS` | `Kinds` | `1` |  |
| `WRITES` | `Kinds` | `2` |  |
| `INPUTS` | `Kinds` | `4` |  |
| `OUTPUTS` | `Kinds` | `8` |  |
| `NO_ORDERINGS` | `Orderings` | `Orderings{...}` | no orderings, of a row whose own fixed bits decide its order whole |
| `UNORDERED` | `Order` | `Order{...}` | the order of a row that orders no access around it |
| `NONE` | `Transfer` | `0` |  |
| `JUMP` | `Transfer` | `1` |  |
| `CALL` | `Transfer` | `2` |  |
| `RETURN` | `Transfer` | `3` |  |
| `TRAP` | `Transfer` | `4` |  |
| `MERGE` | `Transfer` | `5` |  |
| `FAULT` | `Transfer` | `6` |  |
| `NO_TRANSFERS` | `Transfers` | `0` | no transfer of any kind |
| `UNTARGETED` | `Target` | `0` |  |
| `DIRECT` | `Target` | `1` |  |
| `INDIRECT` | `Target` | `2` |  |
| `DEPTH` | `Target` | `3` |  |
| `STRUCTURED` | `Target` | `4` |  |
| `CAUGHT` | `Target` | `5` |  |
| `FUNCTION` | `Target` | `6` |  |
| `NO_TERMS` | `Terms` | `Terms{...}` | no terms, for what holds whatever its operands are |
| `NO_ROLE_RULES` | `RoleRules` | `RoleRules{...}` | no role rules, every operand's role its row's whatever the state and values |
| `NO_TOUCHED` | `Touched` | `Touched{...}` | no registers read or written |
| `NO_REGISTER_RULES` | `RegisterRules` | `RegisterRules{...}` | registers with no rules, the same whatever the operand values |
| `NO_RULES` | `Rules` | `Rules{...}` | a control with no rules, a fixed kind |
| `NO_TEST` | `Comparison` | `0` |  |
| `EQUAL` | `Comparison` | `1` |  |
| `UNEQUAL` | `Comparison` | `2` |  |
| `LESS` | `Comparison` | `3` |  |
| `NOT_LESS` | `Comparison` | `4` |  |
| `BELOW` | `Comparison` | `5` |  |
| `NOT_BELOW` | `Comparison` | `6` |  |
| `ADD` | `Combination` | `0` |  |
| `OR` | `Combination` | `1` |  |
| `AND` | `Combination` | `2` |  |
| `SHL` | `Combination` | `3` |  |
| `INSERT` | `Combination` | `4` |  |
| `SHR` | `Combination` | `5` |  |
| `SAR` | `Combination` | `6` |  |
| `ZERO_EXTEND` | `Spread` | `0` |  |
| `SIGN_EXTEND` | `Spread` | `1` |  |
| `SHIFT_LEFT` | `Spread` | `2` |  |
| `SHIFT_RIGHT` | `Spread` | `3` |  |
| `SHIFT_ARITH` | `Spread` | `4` |  |
| `ROTATE_LEFT` | `Spread` | `5` |  |
| `ROTATE_RIGHT` | `Spread` | `6` |  |
| `BIT_AND` | `Spread` | `7` |  |
| `BIT_OR` | `Spread` | `8` |  |
| `BIT_XOR` | `Spread` | `9` |  |
| `BIT_ANDN` | `Spread` | `10` |  |
| `SWAP` | `Spread` | `11` |  |
| `FIELD_U` | `Spread` | `12` |  |
| `FIELD_S` | `Spread` | `13` |  |
| `LOAD` | `Spread` | `14` |  |
| `LOAD_SIGNED` | `Spread` | `15` |  |
| `STORE` | `Spread` | `16` |  |
| `NO_RELATIONS` | `Relations` | `Relations{...}` | no relations, of a row that states no value it writes as a function of what it reads |
| `ONE` | `Latency` | `0` |  |
| `FEW` | `Latency` | `1` |  |
| `MANY` | `Latency` | `2` |  |
| `SERIAL` | `Latency` | `3` |  |
| `UNTIMED` | `Latency` | `4` |  |
| `NO_FIXEDS` | `Fixeds` | `Fixeds{...}` | no fixed operands |
| `NO_WRITES` | `Writes` | `Writes{...}` | no implicit writes |
| `NO_TYPES` | `Types` | `Types{...}` | no types |
| `NO_SIGNATURE` | `Signature` | `Signature{...}` | the signature of an instruction that takes and leaves nothing |
| `NO_VALUES` | `Values` | `Values{...}` | the values of an instruction that defines none |
| `NO_ENTRIES` | `Entries` | `Entries{...}` | no entries |
| `FLAT` | `Structure` | `0` |  |
| `OPENS` | `Structure` | `1` |  |
| `LOOPS` | `Structure` | `2` |  |
| `CATCHES` | `Structure` | `3` |  |
| `SPLITS` | `Structure` | `4` |  |
| `CLOSES` | `Structure` | `5` |  |

## Types

### Set

```mach
pub rec Set {
    words: *u64;
    len:   u32;
}
```

a set of a register file's rows as a static bitset, bit n of word n / 64 for
row n, its length at most the words the file spans and an empty set nil

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `*u64` | the words |
| `len` | `u32` | how many words there are |

### Flags

```mach
pub rec Flags {
    read:      Set;
    written:   Set;
    undefined: Set;
    kept:      Set;
}
```

flag rows an instruction reads and writes, each flag a row of the file's flags class

| Field | Type | |
| :--- | :--- | :--- |
| `read` | `Set` | the flags whose values it reads |
| `written` | `Set` | the flags it leaves defined |
| `undefined` | `Set` | the flags it leaves unspecified. a flag in written and undefined is defined for some operand values only, as x86 of after a shift by more than one |
| `kept` | `Set` | the flags some operand values leave as they were, as an x86 shift by a zero count leaves every flag |

### Typed

```mach
pub rec Typed {
    element:    u8;
    components: u8;
}
```

the width of an access a typed stream's types decide, its element times its count, each read off the type an operand
names or holds: the type an id of a type names, or the type of the value any other id names

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `u8` | the operand whose type is each element, its pointee for a pointer, as the pointer of spir-v OpenCL.std vloadn, NO_OPERAND for the width's own element |
| `components` | `u8` | the operand whose type's components count the elements, one for a scalar, as the result type of OpenCL.std vloadn, NO_OPERAND for one element |

### Count

```mach
pub tag Count: u8 {
    one;
    register: u32;
    operand:  u8;
    unstated;
    popped: u8;
    typed:  Typed;
}
```

how many elements an access covers. a register, an operand or a popped value decides the count, which follows from
its value by whatever arithmetic the instruction applies and need not equal it, so a reader takes the count as
depending on that value and sizes no access from it. a typed count follows from types alone, which are no value, so
no value decides it, but a reader that does not resolve the stream's types sizes no access from it either

| Case | Payload | |
| :--- | :--- | :--- |
| `one` |  | exactly one |
| `register` | `u32` | a count the value of the register at this row decides, as rcx of x86 rep movs, or vl of a risc-v vector access, whose segment accesses cover nf elements for each and whose mask accesses vl bits rounded up to bytes |
| `operand` | `u8` | a count the value of this operand decides, as the size register of aarch64 cpyp or the size id of spir-v OpCopyMemorySized |
| `unstated` |  | a count no operand, register or popped value decides, as the cache block a risc-v cbo.zero clears, whose size the platform fixes |
| `popped` | `u8` | a count the value the instruction pops at this depth from the top of what it pops decides, as the length wasm memory.copy takes from its operand stack |
| `typed` | `Typed` | a count, and an element when the width's own is 0, the types of operands decide, as spir-v GLSL.std.450 Modf writes the pointee of its pointer operand |

### Width

```mach
pub rec Width {
    element: masc.core.quantity.Scaled;
    count:   Count;
}
```

the bits an access covers, element times count

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `masc.core.quantity.Scaled` | the bits of one element, which may scale with the file's vector length as an sve load's does |
| `count` | `Count` | how many elements it covers |

### Indexed

```mach
pub rec Indexed {
    at:    u32;
    scale: u8;
}
```

a register an access's address adds to its base, and the factor its value is multiplied by

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the register's row of the file, or the index of the register operand that holds it |
| `scale` | `u8` | the factor, as 1 of x86 xlat's al |

### Index

```mach
pub tag Index: u8 {
    none;
    register: Indexed;
    operand:  Indexed;
}
```

the index an access's address adds, beside its base or the operand that is or holds its address. a reader takes a
member it does not know as an address it cannot place, which is sound, so a further form, as a scaled vector index,
is a drop-in member

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no index |
| `register` | `Indexed` | the register at a row of the file, which no operand names, as al of x86 xlat |
| `operand` | `Indexed` | the register operand at an index |

### Access

```mach
pub rec Access {
    role:     masc.core.operand.Role;
    operand:  u8;
    base:     u32;
    forming:  masc.core.operand.Positions;
    offset:   i64;
    width:    Width;
    governor: u8;
    pop:      u8;
    index:    Index;
}
```

a memory access the operands do not state whole: an access no memory
operand names, an access through a pointer an operand holds, the access of
a memory operand whose width is not constant, whose own width is then 0, or
the access of a memory operand whose address further operands move, as the
bit offset x86 bts reads from a register

| Field | Type | |
| :--- | :--- | :--- |
| `role` | `masc.core.operand.Role` | read, written or both, NONE for an access through a memory operand, which takes its role |
| `operand` | `u8` | the operand whose value is or forms the address, NO_OPERAND when none does |
| `base` | `u32` | the register row holding the address when no operand does, as rsi of x86 movs, NO_ROW when an operand does or the address comes from where no row names, as wasm's operand stack |
| `forming` | `masc.core.operand.Positions` | further operands whose values form the address, as the stride of a risc-v strided load, a wasm memarg's offset or the bit offset of x86 bts |
| `offset` | `i64` | bytes added to the address the operand or base states, as -8 for x86 push's store below rsp at 64 bits, 0 for an access at the address itself. it places only an access an operand or base addresses |
| `width` | `Width` | the bits it covers |
| `governor` | `u8` | the operand whose value decides which elements it touches, as an sve governing predicate or a risc-v vector mask, NO_OPERAND when none |
| `pop` | `u8` | the popped value that is the address, by its depth plus one, as the address wasm i32.load pops or the index table.get does, 0 for an address no popped value holds |
| `index` | `Index` | the register the address adds, scaled, as al of x86 xlat beside its base rbx, Index.none for none |

### Accesses

```mach
pub rec Accesses {
    at:  *Access;
    len: u32;
}
```

accesses as a pointer to static accesses and a count

### Kinds

```mach
pub def Kinds: u8
```

the kinds of access an ordering orders, as bits

| Field | Type | |
| :--- | :--- | :--- |
| `READS` |  | memory reads |
| `WRITES` |  | memory writes |
| `INPUTS` |  | device input, as risc-v fence's i |
| `OUTPUTS` |  | device output, as risc-v fence's o |

### Ordering

```mach
pub rec Ordering {
    operand: u8;
    mask:    u32;
    value:   u32;
    before:  Kinds;
    after:   Kinds;
}
```

what one bit pattern of an operand's value orders, where the encoding carries the ordering in a field an operand
holds, as risc-v fence's pred and succ, an amo's aq and rl, and aarch64 dmb's option. the operand's value meets it
when the bits under mask equal value, and then its kinds join the order's own

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand by its index plus one |
| `mask` | `u32` | the bits of its value tested |
| `value` | `u32` | what those bits must be |
| `before` | `Kinds` | the kinds before it that it then orders |
| `after` | `Kinds` | the kinds after it that it then orders |

### Orderings

```mach
pub rec Orderings {
    at:  *Ordering;
    len: u32;
}
```

orderings as a pointer to static orderings and a count

### Order

```mach
pub rec Order {
    before:    Kinds;
    after:     Kinds;
    semantics: u8;
    failure:   u8;
    scope:     u8;
    execution: u8;
    by:        Orderings;
}
```

how an instruction orders the memory accesses around it beyond its own, as a fence, a barrier, or an atomic access's
acquire and release. it accesses nothing itself: what it accesses is its accesses'. an access before it of a kind in
before stays before it, and an access after it of a kind in after stays after it, so an acquire states its after, a
release its before, and a full fence both. an order whose before and after are both empty and that has no orderings
orders nothing, and its operands are none. every operand is named by its index plus one, 0 for none

| Field | Type | |
| :--- | :--- | :--- |
| `before` | `Kinds` | the kinds of access before it that it may order against those after it, as risc-v fence's predecessor set |
| `after` | `Kinds` | the kinds of access after it that it may order, as risc-v fence's successor set |
| `semantics` | `u8` | the operand whose value decides which of those it orders and how strongly, as spir-v's Memory Semantics, 0 when before and after state the ordering whole |
| `failure` | `u8` | the operand whose value decides the ordering instead when its access writes nothing, as the Unequal semantics of spir-v OpAtomicCompareExchange |
| `scope` | `u8` | the operand whose value decides among which agents the ordering holds, as spir-v's memory Scope or aarch64 dmb's shareability domain, 0 for all |
| `execution` | `u8` | the operand whose value decides which agents it also waits for, as the execution Scope of spir-v OpControlBarrier, 0 for an instruction that waits for none |
| `by` | `Orderings` | the bit patterns of operand values whose kinds join before and after when the value meets them, none where the row's own fixed bits decide the order whole |

### Transfer

```mach
pub def Transfer: u8
```

how an instruction transfers control

| Field | Type | |
| :--- | :--- | :--- |
| `NONE` |  | it falls through |
| `JUMP` |  | to its target |
| `CALL` |  | to its target, returning after it |
| `RETURN` |  | to the address its caller left |
| `TRAP` |  | to a handler that resumes at the next instruction, so it falls through after it, as a system call (x86 syscall, risc-v ecall, aarch64 svc) or a breakpoint a debugger continues from. what it writes by the architecture is its effect's, as rcx and r11 of x86 syscall, and what the handler's convention writes, as a system call's result, is the consumer's |
| `MERGE` |  | nowhere: it falls through and names the block a structured construct merges at, as spir-v OpSelectionMerge and OpLoopMerge, which a reader of structured control takes as the end of the construct the next branch opens |
| `FAULT` |  | to a handler that never resumes at the next instruction, so nothing falls through, as x86 ud2, aarch64 udf, wasm unreachable and throw, and spir-v OpKill |

### Transfers

```mach
pub def Transfers: u8
```

the kinds of transfer something makes, a set of facts rather than one of them ranked first: bit 1 \<\< t for each
Transfer t it makes, NONE's never set, as a block that returns and on its way calls and traps holds RETURN, CALL and
TRAP. a kind added to Transfer is a bit of its own

### Target

```mach
pub def Target: u8
```

where a jump or call goes

| Field | Type | |
| :--- | :--- | :--- |
| `UNTARGETED` |  | it has no target, as a return, a trap or a fault |
| `DIRECT` |  | to a target the instruction encodes, a relative offset, an address or a label |
| `INDIRECT` |  | to a target an operand's value holds, a register or memory |
| `DEPTH` |  | to the label of the structured block an operand's value counts outward to, as wasm br, br_if and br_table, whose label stack the set's stream keeps |
| `STRUCTURED` |  | to where the block the instruction opens or splits goes on, as its structure states: wasm if to its block's second arm, or the block's end when it has none, and else to its block's end |
| `CAUGHT` |  | to the labels the catches of the blocks open around it name, or out of the function when none takes it, as wasm throw and throw_ref. a call in such a block goes there too when its callee throws (`raises`) |
| `FUNCTION` |  | to another function, whose return is this one's, as wasm return_call and its kin, named by an operand or by the popped value `chooses` names. a tail call leaves the function, so the path through it ends there. a machine set's jump states no such row, as one row jumps within a function and out of it, and the caller states it (`masc.walk.Site`, `masc.walk.Call`) |

### Test

```mach
pub tag Test: u8 {
    register:  Set;
    immediate: i64;
    enumerant: u32;
    condition: u32;
    id:        u32;
    absent;
}
```

a test of one operand's value, the one form every value-dependent effect states its rules in. an operand holding a
symbol has a value fixed only once the symbol resolves, so a term testing it is never decided and the query answers
undecided naming that operand, a reader then holding the instruction to Registers.may and Registers.must. check
admits such a rule, since an immediate an x86 shift count rule tests may hold a symbol

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `Set` | the operand is a register whose row in the file is in the set, as risc-v rd being x1 or x5 |
| `immediate` | `i64` | the operand is an immediate of exactly this value |
| `enumerant` | `u32` | the operand is an enumerant of exactly this value, as a risc-v rounding mode being dyn or an x86 repeat prefix being rep |
| `condition` | `u32` | the operand is a condition of exactly this value, as an aarch64 condition code being eq |
| `id` | `u32` | the operand is an id of exactly this value, as a spir-v id naming a builtin |
| `absent` |  | the operand is an optional operand given no value, as an x86 evex opmask left out for no masking |

### Term

```mach
pub rec Term {
    operand: u8;
    test:    Test;
}
```

one operand's test

### Terms

```mach
pub rec Terms {
    at:  *Term;
    len: u32;
}
```

terms as a pointer to static terms and a count

### RoleRule

```mach
pub rec RoleRule {
    operand: u8;
    terms:   Terms;
    mask:    u64;
    state:   u64;
    role:    masc.core.operand.Role;
}
```

a role an operand has in place of its row's when the instruction's operand values meet every term and the
configuration state in force (`masc.core.config`) meets the state test. the row's role (`operand.Operand.role`) is
what the operand may do under every state and value, so a rule only narrows it, and a reader that resolves no rule
reads the row's role and is sound. a rule has at least one term or a nonzero mask. a row whose own encoding decides
the role states it on the operand and no rule, as sve's merging `/m` and zeroing `/z` forms are rows of their own

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand whose role it replaces |
| `terms` | `Terms` | the operand values it holds under, every one must hold, as a risc-v vm being unmasked, an x86 evex opmask being absent or its `{z}` being given |
| `mask` | `u64` | the bits of the configuration state it tests, 0 for a rule no state decides |
| `state` | `u64` | what those bits must be, as risc-v vtype's vta and vma both set |
| `role` | `masc.core.operand.Role` | the operand's role then, within the row's, as WRITE for a destination no element of which is kept |

### RoleRules

```mach
pub rec RoleRules {
    at:  *RoleRule;
    len: u32;
}
```

role rules as a pointer to static rules and a count. rules of one operand that can both hold state one role, so
their order means nothing, as x86's opmask being absent and its `{z}` being given each leave no element kept

### Touched

```mach
pub rec Touched {
    read:    Set;
    written: Set;
}
```

registers an instruction reads and writes. a register in written is certainly written and given a new value, and a
write that may keep any of a register's old value, as a vector destination's tail or inactive elements or an accrued
register's flags, is in read as well, since the new value depends on the old. a reader takes the read of a decided
Answer as live in and its written as a kill and a definition after it, and an undecided one, whose values do not yet
choose the rule, as Registers.may's read live in and Registers.must's written killed. check refuses a row that breaks
this where the register file states the facts that decide it, an ACCRUED register or a vector register written while
the LENGTH register is read

| Field | Type | |
| :--- | :--- | :--- |
| `read` | `Set` | the registers it reads, or writes keeping some of their old value |
| `written` | `Set` | the registers it writes |

### RegisterRule

```mach
pub rec RegisterRule {
    terms:   Terms;
    touched: Touched;
}
```

the registers an instruction reads and writes when its operand values meet
every term, the sets that replace the row's own. a rule has at least one
term, since the row's own sets are what an instruction has when no rule holds

| Field | Type | |
| :--- | :--- | :--- |
| `terms` | `Terms` | every one must hold |
| `touched` | `Touched` | the registers it reads and writes then |

### RegisterRules

```mach
pub rec RegisterRules {
    at:  *RegisterRule;
    len: u32;
}
```

register rules as a pointer to static rules and a count

### Ruled

```mach
pub rec Ruled {
    otherwise: Touched;
    rules:     RegisterRules;
    may:       Touched;
    must:      Touched;
}
```

registers an instruction reads and writes that no operand names, decided by its operand values through its rules. a
reader asks `implicit` with operand values, or `may` or `must` without them or when `implicit` is undecided, and never
reads `otherwise` itself, which alone fails open whenever a rule holds. the generator derives `may` and `must`

| Field | Type | |
| :--- | :--- | :--- |
| `otherwise` | `Touched` | the registers it touches when no rule holds |
| `rules` | `RegisterRules` | the registers it touches instead for some operand values, as a risc-v rounding mode of dyn reading frm, or an x86 repeat prefix reading and writing rcx. no two rules can both hold, so their order means nothing |
| `may` | `Touched` | the union of otherwise and every rule's, what some operand values touch. a write some values make keeping some of the old value is in may.read, as it is in that rule's read |
| `must` | `Touched` | the intersection of otherwise and every rule's, what every operand value touches. a register in may.written and not in must.written is written by some values only, so a reader with no values, or with an undecided answer, kills must.written alone |

### Opaque

```mach
pub rec Opaque {
    may:  Touched;
    must: Touched;
}
```

registers an instruction reads and writes that no operand names and no operand value decides, as an encoding a source
states by its fields with no row's facts. `implicit` is always undecided for it, so a reader takes `may` and `must`

| Field | Type | |
| :--- | :--- | :--- |
| `may` | `Touched` | every register it may read and write, which may name registers the selection lacks, since a reader takes it as live in and clobbered, which is sound whatever the encoding does |
| `must` | `Touched` | the registers it surely reads and writes, within may, which the walks hold to the selection |

### Registers

```mach
pub tag Registers: u8 {
    ruled:  Ruled;
    opaque: Opaque;
}
```

registers an instruction reads and writes that no operand names, as rsp of x86 push or the link register of aarch64
bl. flag rows are stated under flags

| Case | Payload | |
| :--- | :--- | :--- |
| `ruled` | `Ruled` | decided by operand values through rules |
| `opaque` | `Opaque` | decided by no operand value |

### Rule

```mach
pub rec Rule {
    terms:       Terms;
    transfer:    Transfer;
    target:      Target;
    conditional: bool;
}
```

a transfer an instruction has when its operand values meet every term, the
shape that replaces the row's own. a rule has at least one term, since the
control's own fields are what an instruction has when no rule holds. the
operand holding the target and the value choosing it are kept unless the rule
leaves no target, and the condition unless the rule is not conditional

| Field | Type | |
| :--- | :--- | :--- |
| `terms` | `Terms` | every one must hold |
| `transfer` | `Transfer` | what it does then |
| `target` | `Target` | where it goes then |
| `conditional` | `bool` | whether it may fall through then |

### Rules

```mach
pub rec Rules {
    at:  *Rule;
    len: u32;
}
```

rules as a pointer to static rules and a count

### Comparison

```mach
pub def Comparison: u8
```

how a conditional transfer's test compares the values of its two registers for the transfer to be taken, each as
wide as the register: equal, not equal, less and not less as signed and as unsigned numbers. NO_TEST for a row that
states none, as one deciding by flags

### Compared

```mach
pub rec Compared {
    comparison: Comparison;
    left:       u8;
    right:      u8;
}
```

the comparison a conditional transfer is taken by, of the values of registers its operands name alone, as risc-v
bltu's `rs1 <u rs2`

| Field | Type | |
| :--- | :--- | :--- |
| `comparison` | `Comparison` | how they compare when it is taken, NO_TEST for none |
| `left` | `u8` | the operand holding the first register |
| `right` | `u8` | the operand holding the second, NO_OPERAND for one compared with zero |

### Control

```mach
pub rec Control {
    transfer:    Transfer;
    target:      Target;
    conditional: bool;
    operand:     u8;
    rules:       Rules;
    condition:   u8;
    chooses:     u8;
    compared:    Compared;
}
```

an instruction's control transfer

| Field | Type | |
| :--- | :--- | :--- |
| `transfer` | `Transfer` | what it does |
| `target` | `Target` | where a jump or call goes |
| `conditional` | `bool` | whether it may fall through instead, decided by the values it reads, or by its condition when it states one |
| `operand` | `u8` | the operand holding the target, NO_OPERAND when the target is implicit or structural |
| `rules` | `Rules` | the transfers it has instead for some operand values, as risc-v jalr being a return when it writes x0 and reads ra, and the fields above when none holds. no two rules can both hold, so their order means nothing. a fixed kind states none |
| `condition` | `u8` | the popped value that alone decides whether a conditional transfer is taken, by its depth plus one, as the i32 wasm br_if and if pop, 0 for one decided by every value it reads |
| `chooses` | `u8` | the popped value that chooses the target, by its depth plus one, as wasm br_table's index, the table index call_indirect pops and the reference call_ref pops, 0 for none |
| `compared` | `Compared` | what decides a conditional transfer from registers it reads, which a reader knowing their values may decide, NO_TEST for none |

### Delta

```mach
pub rec Delta {
    bytes:   i32;
    operand: u8;
}
```

a change to the stack pointer of bytes plus the value of an operand

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `i32` | the fixed part, negative toward a downward stack's growth |
| `operand` | `u8` | an immediate operand whose value is added, as x86 ret imm16's, NO_OPERAND when none |

### Stack

```mach
pub tag Stack: u8 {
    none;
    delta: Delta;
    opaque;
}
```

what an instruction does to the stack pointer, the register of the file
flagged STACK, beyond what an operand naming it states, as an address
writeback of aarch64 stp with sp as base states its own change

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing |
| `delta` | `Delta` | it changes by a delta, as x86 push, pop, call and ret |
| `opaque` |  | it changes by an amount no delta states, as x86 leave and enter |

### Place

```mach
pub tag Place: u8 {
    operand: u8;
    row:     u32;
}
```

the register a relation writes

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the register operand at this index |
| `row` | `u32` | the register at this row of the file, which no operand names, as rsp of x86 leave |

### Source

```mach
pub tag Source: u8 {
    operand: u8;
    row:     u32;
    base:    u8;
}
```

the register a relation reads the value it starts from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the register operand at this index |
| `row` | `u32` | the register at this row of the file, which no operand names, as rbp of x86 leave |
| `base` | `u8` | the base register of the memory operand at this index, as x86 lea's. an address of that operand with an index register, a symbol or a mode other than OFFSET has no base value alone, so the relation states nothing |

### Addend

```mach
pub tag Addend: u8 {
    none;
    immediate:    u8;
    displacement: u8;
    held:         u8;
}
```

what a relation adds to the value it starts from

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing, as a copy |
| `immediate` | `u8` | the value of the immediate operand at this index. one holding a symbol has no value until it resolves, so the relation states nothing |
| `displacement` | `u8` | the displacement of the memory operand at this index, the one whose base the relation starts from |
| `held` | `u8` | the value of the register or enumerant operand at this index, which the relation states no number for, as aarch64's post-index `x1` and `#16` of `ld1 {v0.4s}, [x0], x1` |

### Offset

```mach
pub rec Offset {
    from:     Source;
    by:       Addend;
    negated:  bool;
    shift:    u8;
    step:     u8;
    constant: i64;
    when:     u8;
    equals:   i64;
}
```

a register's value as another's plus a number: from, plus the addend shifted left by step times the value of the
shift operand and negated when the encoding subtracts it, plus the constant, as risc-v addi, aarch64 sub sp, sp, #1,
lsl #12 and x86 lea rbp, [rsp + 16]. a register addend (`Addend.held`) is shifted and negated alike, as aarch64's
`add x0, x1, x2, lsl #3` and risc-v sub

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Source` | the register it starts from |
| `by` | `Addend` | the addend |
| `negated` | `bool` | whether the addend is subtracted, as a sub's immediate |
| `shift` | `u8` | the immediate or enumerant operand whose value times step is the addend's left shift, as aarch64's `lsl #12` of value 1, NO_OPERAND for none |
| `step` | `u8` | the bits each unit of the shift operand's value shifts by, 0 when there is no shift operand |
| `constant` | `i64` | a number added whatever the operands |
| `when` | `u8` | the enumerant or immediate operand whose value must be `equals` for the relation to hold at all, as the shift type of aarch64's shifted register add, whose relation holds for lsl alone, NO_OPERAND for none |
| `equals` | `i64` | the value `when` must hold |

### Number

```mach
pub rec Number {
    operand:  u8;
    shift:    u8;
    step:     u8;
    extend:   u8;
    inverted: bool;
}
```

a register's value as a number an instruction builds from one immediate operand alone, with no register read and no
address, as risc-v lui and aarch64 movz: the operand's value shifted left by step bits for each unit of the shift
operand's value, or by step bits where there is none, inverted where the encoding writes the complement, as aarch64
movn, and sign-extended from bit extend - 1, as lui's 32-bit result is on rv64

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the immediate operand |
| `shift` | `u8` | the immediate or enumerant operand whose value times step is the left shift, as movz's `lsl #16`, whose value is 16, NO_OPERAND for a shift of step bits |
| `step` | `u8` | the bits each unit of the shift operand's value shifts by, or the shift itself where there is none |
| `extend` | `u8` | the bits the result is sign-extended from, 0 for none |
| `inverted` | `bool` | whether the shifted value is complemented, as movn writes it |

### Combination

```mach
pub def Combination: u8
```

how a combined value is made of the register read and the immediate

| Field | Type | |
| :--- | :--- | :--- |
| `ADD` |  | their sum, as risc-v addiw before it sign-extends the word |
| `OR` |  | their bitwise or, as aarch64 `orr x0, xzr, #0x1000` |
| `AND` |  | their bitwise and |
| `SHL` |  | the register shifted left by the immediate, as risc-v slli |
| `INSERT` |  | the register with the bits the immediate fills, `width` of them at the shift, replaced by it, as aarch64 movk |
| `SHR` |  | the register's low `extend` bits, or all of them for none, shifted right by the immediate with zeros, as risc-v srliw before it sign-extends the word |
| `SAR` |  | the same shifted right with copies of their top bit, as risc-v sraiw |

### Combined

```mach
pub rec Combined {
    from:    Source;
    operand: u8;
    by:      Combination;
    shift:   u8;
    step:    u8;
    width:   u8;
    extend:  u8;
}
```

a register's value as another register's combined with an immediate by an operation that is no offset, so the written
register holds a number only where the one read does: the immediate shifted left by step bits for each unit of the
shift operand's value, combined with the register read, and the result sign-extended from bit extend - 1. a reader
takes a register read that holds no number as leaving the written one none, as an or of a frame address is no frame
address

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Source` | the register read |
| `operand` | `u8` | the immediate operand |
| `by` | `Combination` | how the two combine |
| `shift` | `u8` | the immediate or enumerant operand whose value times step shifts the immediate left, as movk's `lsl #16`, NO_OPERAND for none |
| `step` | `u8` | the bits each unit of the shift operand's value shifts by, 0 when there is no shift operand |
| `width` | `u8` | for INSERT, the bits the immediate replaces, 0 for any other |
| `extend` | `u8` | the bits the result is sign-extended from, 0 for none |

### Same

```mach
pub rec Same {
    from: Source;
    with: u8;
}
```

a register's value that depends on nothing it reads when the two register operands name the same register, as
integer lane equality (`pcmpeqb/w/d/q`, `vpcmpeqb/w/d/q`) writes all ones whatever the register held

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Source` | the first register operand read |
| `with` | `u8` | the second register operand read |

### Holds

```mach
pub tag Holds: u8 {
    offset:   Offset;
    formed:   u8;
    number:   Number;
    combined: Combined;
    bytes:    Bytes;
    fixed:    i64;
    same:     Same;
}
```

what a relation states the written register holds. a reader takes a member it does not know as stating nothing,
which is sound, so a member is added without changing any reader: a scaled index is a drop-in member

| Case | Payload | |
| :--- | :--- | :--- |
| `offset` | `Offset` | another register's value plus a number |
| `formed` | `u8` | the value the instruction forms from the operand at this index and its own address alone, the value a relocation of a symbol in that operand is defined against, as risc-v auipc's pc plus its immediate shifted, aarch64 adrp's page, adr's target and x86 mov's immediate. a reader knows its number only through the relocation, so `affine` states nothing of it |
| `number` | `Number` | a number the instruction builds from an immediate alone, which a relocation of a symbol in that operand fills as `formed`'s does, and which is a value of its own where no site fills it |
| `combined` | `Combined` | another register's value combined with an immediate, a number where that register holds one |
| `bytes` | `Bytes` | which bytes of what it reads each byte of the register written is computed from alone |
| `fixed` | `i64` | a number the instruction leaves whatever it reads, as every risc-v vector instruction leaves vstart zero |
| `same` | `Same` | two register operands whose equality leaves a constant independent of what they read |

### Spread

```mach
pub def Spread: u8
```

how the bytes of a register written follow from the bits of what the instruction reads, each bit of the result one
input bit or a constant, or one bit of each input combined bit by bit, so no carry or count reaches across bits

| Field | Type | |
| :--- | :--- | :--- |
| `ZERO_EXTEND` |  | the low `bits` bits of the register read, the rest zero |
| `SIGN_EXTEND` |  | the low `bits` bits of the register read, the rest copies of the highest of them |
| `SHIFT_LEFT` |  | the register read shifted left by the count, zeros shifted in, within the register written |
| `SHIFT_RIGHT` |  | shifted right, zeros shifted in |
| `SHIFT_ARITH` |  | shifted right, copies of its highest bit shifted in |
| `ROTATE_LEFT` |  | rotated left by the count within the register written |
| `ROTATE_RIGHT` |  | rotated right |
| `BIT_AND` |  | the register read and the other operand, bit by bit, a register `with` or an immediate `count` |
| `BIT_OR` |  | their bitwise or |
| `BIT_XOR` |  | their bitwise exclusive or |
| `BIT_ANDN` |  | the register read and the complement of the other operand, bit by bit, as aarch64 bic |
| `SWAP` |  | the register read with its bytes in the reverse order, within the register written |
| `FIELD_U` |  | aarch64 ubfm of the register read: immr the count and imms the `limit`, the rest zero |
| `FIELD_S` |  | aarch64 sbfm, the rest copies of the field's highest bit |
| `LOAD` |  | the bytes of the instruction's one memory access, the lowest address its lowest byte, zero past them |
| `LOAD_SIGNED` |  | the same, copies of the highest bit past them |
| `STORE` |  | the instruction's one memory access takes the low bytes of the register read, its lowest byte at the lowest address, and the relation's register is the one read, which it does not write |

### Bytes

```mach
pub rec Bytes {
    from:   Source;
    spread: Spread;
    count:  u8;
    bits:   u8;
    limit:  u8;
    with:   u8;
    shift:  u8;
    step:   u8;
    when:   u8;
    equals: i64;
}
```

a register written whose every bit is one bit of what the instruction reads, a constant, or bits of its inputs at one
position combined bit by bit, so a reader can hold its secrecy per byte, as masc's walk does: a byte written depends
only on the bytes the spread names, and on none for a constant one. a reader takes a spread whose operands hold no
number where it needs one as stating nothing

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Source` | the register read, unused by a load, and for a store the register whose bytes the access takes |
| `spread` | `Spread` | how |
| `count` | `u8` | the immediate operand holding a shift's or a rotate's count in bits, a bitwise combination's immediate, or a field's immr, field.NO_OPERAND for none |
| `bits` | `u8` | an extension's width, or a shift's count where no operand holds it, as x86's shift by one, 0 for none |
| `limit` | `u8` | a field's imms operand, field.NO_OPERAND for none |
| `with` | `u8` | the register operand a bitwise combination reads besides `from`, field.NO_OPERAND for an immediate |
| `shift` | `u8` | the immediate operand whose value times step shifts `with` left first, as aarch64's `orr x0, x0, x1, lsl #32`, field.NO_OPERAND for none |
| `step` | `u8` | the bits each unit of the shift operand's value shifts by |
| `when` | `u8` | the operand whose value must be `equals` for the relation to hold, as the shift type of aarch64's shifted register orr, lsl being 0, field.NO_OPERAND for none |
| `equals` | `i64` | the value `when` must hold |

### Relation

```mach
pub rec Relation {
    to:    Place;
    holds: Holds;
}
```

a value an instruction writes, stated as a function of the values it reads, so a reader can follow a register
through code, as the walk follows the stack and frame pointers. it holds in the low bits of the narrower of the
registers it names, the bits the operation computes, and states nothing of a wider register's bits above them,
which the write itself states (`operand.Write`). a change to the stack pointer no operand names is the stack
pointer's own (`Stack`), and an address writeback its address's (`operand.Mode`)

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `Place` | the register written |
| `holds` | `Holds` | what it holds after |

### Relations

```mach
pub rec Relations {
    at:  *Relation;
    len: u32;
}
```

relations as a pointer to static relations and a count, each register written at most once

### Affine

```mach
pub rec Affine {
    to:   masc.core.register.Id;
    from: masc.core.register.Id;
    by:   i64;
}
```

a relation under operand values: the register written holds the register read plus `by`, in the low bits of the
narrower of the two

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `masc.core.register.Id` | the register written |
| `from` | `masc.core.register.Id` | the register read |
| `by` | `i64` | the number added, wrapping as the registers' bits do |

### Latency

```mach
pub def Latency: u8
```

how long an instruction takes, as a scheduler weighs it

| Field | Type | |
| :--- | :--- | :--- |
| `ONE` |  | a single-cycle operation |
| `FEW` |  | a pipelined multi-cycle operation, as a multiply or most floating point |
| `MANY` |  | a long unpipelined operation, as a divide or a square root |
| `SERIAL` |  | microcoded or serializing, as x86 cpuid or rep movs |
| `UNTIMED` |  | a typed stream's instruction a later compiler schedules, as spir-v and wasm |

### Fixed

```mach
pub rec Fixed {
    operand:  u8;
    register: u32;
}
```

an operand that must be one register, as the cl count of an x86 variable
shift or the rax and rdx of a one-operand multiply. encode refuses any other
register, and decode fills it when no field holds it

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the operand |
| `register` | `u32` | the register's row in the file |

### Fixeds

```mach
pub rec Fixeds {
    at:  *Fixed;
    len: u32;
}
```

fixed operands as a pointer to static fixed operands and a count

### ImplicitWrite

```mach
pub rec ImplicitWrite {
    row:   u32;
    write: masc.core.operand.Write;
}
```

a write of a register no operand names that states what it leaves, as an operand's write states it, where the
row's encoding decides it: x86 vex vpcmpistrm writes xmm0 and zeroes the rest of its vector register, where legacy
pcmpistrm keeps it. a register the effect writes and no entry names writes as its row states

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the register's row in the file, one the effect may write |
| `write` | `masc.core.operand.Write` | what the write leaves |

### Written

```mach
pub rec Written {
    at:    masc.core.register.Id;
    write: masc.core.operand.Write;
}
```

a register an instruction writes and what the write leaves, the one shape of a write whoever states it: an operand by
its operand's write, a register no operand names by its effect's (`ImplicitWrite`), else as its row states

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `masc.core.register.Id` | the register |
| `write` | `masc.core.operand.Write` | what the write leaves |

### Writes

```mach
pub rec Writes {
    at:  *ImplicitWrite;
    len: u32;
}
```

implicit writes as a pointer to static entries and a count, each row at most once

### TypeRef

```mach
pub tag TypeRef: u8 {
    fixed:    u32;
    variable: u8;
    operand:  u8;
    less:     u8;
    results;
    polymorphic;
}
```

a type on a typed stream's operand stack, in the set's own type language (`masc.core.stream`). a signature states
which types it takes and leaves, and where a type turns on what the stream defined, it names what the type is read
from: the set's stream hooks resolve it under the stream's state, so the effect holds the reference and never the
resolution

| Case | Payload | |
| :--- | :--- | :--- |
| `fixed` | `u32` | the type of this code in the set's types, as wasm's i32 |
| `variable` | `u8` | the type a type variable of this number binds, the same wherever it appears in one signature, as the t of wasm `select`, which pops two values of one type and pushes one |
| `operand` | `u8` | the types the operand of this index states, which the stream hooks resolve: one type for an operand that names one, as wasm `select t`, a local's or a memory's address type, and a spir-v result type operand, and a sequence for an operand naming a function type, a block type or a label, its params where popped and its results where pushed, a label's results being the types a branch to it carries, as wasm `call`, `block` and `br_table` |
| `less` | `u8` | the types the operand of this index states but the last, so a signature's pushes state what falls through beside the types `operand` states a label takes, as wasm `br_on_non_null`, whose label takes the reference it pops last and which leaves it only to the branch |
| `results` |  | the results of the function the stream is in, which no operand names, as wasm `return` pops. the stream hooks resolve it from the state they keep for the function being read (`stream.Hooks.make`, `begin`) |
| `polymorphic` |  | any sequence of types, as the stack after wasm `unreachable`, `br` or `br_table`, which a validator takes as matching whatever follows |

### Types

```mach
pub rec Types {
    at:  *TypeRef;
    len: u32;
}
```

types as a pointer to static types and a count

### Signature

```mach
pub rec Signature {
    pops:   Types;
    pushes: Types;
}
```

what an instruction of a typed stream takes from and leaves on its operand stack, deepest first, as wasm states an
instruction's type. a set whose stream has no operand stack, a machine set or spir-v, states none

| Field | Type | |
| :--- | :--- | :--- |
| `pops` | `Types` | the types it takes |
| `pushes` | `Types` | the types it leaves |

### Values

```mach
pub rec Values {
    defines: u8;
    type:    u8;
}
```

the operands by which an instruction of a typed stream defines a value in static single assignment form, as spir-v's
result id and result type, each by its index plus one, 0 for none, so a machine row states none

| Field | Type | |
| :--- | :--- | :--- |
| `defines` | `u8` | the id operand naming the value it defines |
| `type` | `u8` | the id operand naming that value's type |

### Entry

```mach
pub rec Entry {
    operand: u8;
    role:    masc.core.operand.Role;
}
```

an entry of one of a typed stream's index spaces that an instruction reads or writes through the operand naming it,
as wasm local.get reads the local its operand names and global.set writes the global. the space is the operand's
(`operand.Typed.space`) and the entry its value

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u8` | the id operand naming the entry |
| `role` | `masc.core.operand.Role` | whether the instruction reads it, writes it or both |

### Entries

```mach
pub rec Entries {
    at:  *Entry;
    len: u32;
}
```

entries as a pointer to static entries and a count

### Structure

```mach
pub def Structure: u8
```

what an instruction does to the structured blocks of a typed stream, whose branches name a block by how many blocks
out from the innermost it is (DEPTH). a block's params are the values its opening instruction pops and pushes again,
as the type its block type operand states both ways, which pass into the block as they are, and its results the
values that instruction pushes, which the block leaves where it closes

| Field | Type | |
| :--- | :--- | :--- |
| `FLAT` |  | nothing |
| `OPENS` |  | it opens a block whose label is its end, so a branch to it leaves the block, as wasm block and if |
| `LOOPS` |  | it opens a block whose label is its start, so a branch to it runs the block again, as wasm loop |
| `CATCHES` |  | it opens a block whose label is its end and whose catches take control to labels from any throw in it, directly or through a function a call in it calls, as wasm try_table. the labels count out from around the block, and the stream's hooks read them (`stream.Hooks.catches`) |
| `SPLITS` |  | it ends the first arm of the innermost block and starts its second, as wasm else |
| `CLOSES` |  | it closes the innermost block, as wasm end, the function's body at its outermost |

### Purity

```mach
pub tag Purity: u8 {
    unstated;
    pure;
    impure;
}
```

whether an instruction is a value: its results a function of its operands' values alone, read from nothing else, and
nothing else done, so a reader may move it anywhere its operands are defined, run it where the source did not, merge
it with one of the same operands and drop it when its results are unread. a value accesses no memory, orders nothing,
transfers no control and reads no register or flag no operand names. what a value writes is its results, so a register
set may state one whose effect writes a register no operand names, as flags its operands decide. an instruction whose
behaviour is undefined for some operand values is no value, since running it where the source did not may bring that
about, and neither is one whose result depends on anything its operands do not hold, as a clock, the invocations that
run it beside it, or a state another instruction changes. a reader treats as a value only an instruction stated pure,
so unstated, and a member it does not know, grant nothing, which is sound, and a further form, as one that is a value
for some operand values only, is a drop-in member

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | the set's data does not say, which is neither pure nor impure |
| `pure` |  | it is a value |
| `impure` |  | it is not |

### Effect

```mach
pub rec Effect {
    implicit:  Registers;
    flags:     Flags;
    memory:    Accesses;
    control:   Control;
    stack:     Stack;
    latency:   Latency;
    fixed:     Fixeds;
    writes:    Writes;
    signature: Signature;
    values:    Values;
    entries:   Entries;
    structure: Structure;
    relations: Relations;
    order:     Order;
    roles:     RoleRules;
    purity:    Purity;
}
```

the effect of a row

| Field | Type | |
| :--- | :--- | :--- |
| `implicit` | `Registers` | registers no operand names |
| `flags` | `Flags` | flags read and written |
| `memory` | `Accesses` | accesses the operands do not state whole |
| `control` | `Control` | the control transfer |
| `stack` | `Stack` | the change to the stack pointer |
| `latency` | `Latency` | the latency class |
| `fixed` | `Fixeds` | the operands that must be one register |
| `writes` | `Writes` | what the writes of registers no operand names leave, where the encoding decides it |
| `signature` | `Signature` | what it takes from and leaves on a typed stream's operand stack, none for a set with no operand stack |
| `values` | `Values` | the operands by which it defines a value of a typed stream, none for a row that defines none |
| `entries` | `Entries` | the index space entries it reads and writes through the operands naming them, none for a set with no typed stream |
| `structure` | `Structure` | what it does to a typed stream's structured blocks, FLAT for a set whose stream has none |
| `relations` | `Relations` | the values it writes as functions of the values it reads, none where no relation is stated |
| `order` | `Order` | how it orders the memory accesses around it, UNORDERED for none |
| `roles` | `RoleRules` | the roles its operands have in place of their rows' under some states and operand values, none where every role is its row's |
| `purity` | `Purity` | whether it is a value, unstated where the set's data does not say |

## Functions

### ordered

```mach
pub fun ordered(o: *Order) bool
```

whether `o` orders anything, or may for some operand value

### joined

```mach
pub fun joined(a: *Order, b: *Order) Order
```

the order of `a` and `b` together, as a block of both orders: each kind either orders, and no operand of either,
since the two name operands of different instructions, so semantics and scope that narrowed either are dropped and
the kinds stand whole, which orders at least what each did. neither may hold orderings, `order` having resolved them

### transfer_bit

```mach
pub fun transfer_bit(t: Transfer) Transfers
```

the bit of transfer `t` in a set of transfers, none for NONE

### makes

```mach
pub fun makes(set: Transfers, t: Transfer) bool
```

whether `set` holds transfer `t`

### falls

```mach
pub fun falls(c: *Control) bool
```

whether control may go on to the next instruction after one of control `c`: it transfers nowhere, merges, calls or
traps, each coming back, or its transfer is conditional

### raises

```mach
pub fun raises(c: *Control) bool
```

whether a catch of a block open around an instruction of control `c` may take control from it: it throws, or it calls
what may. a tail call does neither, as the function it leaves holds no block once it has left

### opens

```mach
pub fun opens(s: Structure) bool
```

whether an instruction of structure `s` opens a block

### write_of

```mach
pub fun write_of(e: *Effect, at: u32) masc.core.operand.Write
```

what the effect's write of the register at row `at` leaves, operand.AS_ROW when no entry states it

### words

```mach
pub fun words(file: *masc.core.register.File) u32
```

the words a set over the rows of `file` spans

### has

```mach
pub fun has(file: *masc.core.register.File, set: Set, reg: masc.core.register.Id) bool
```

whether `set`, over the rows of `file`, holds the register `reg`

