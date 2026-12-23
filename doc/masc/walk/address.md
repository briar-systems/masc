[masc](../README.md) / [walk](README.md) / **address**

# masc.walk.address

the addresses the walk places: what a register forms, and the extent each access touches

Source: [`src/walk/address.mach`](../../../src/walk/address.mach)

Uses types from [`masc.codec`](../codec.md), [`masc.core.effect`](../core/effect.md), [`masc.core.footprint`](../core/footprint.md), [`masc.core.operand`](../core/operand.md).

| Functions | |
| :--- | :--- |
| [`moves`](#moves) | the registers `ins` writes as a stated function of what it reads into `w.derived`, with their inputs' secrecy under `p`, and those it gives a known value into `w.moved`: each relation of its row, whose register written holds the one it reads plus what an operand adds where no site fills it, as the base an access writes back, the value read's (`value_of`) moved by the number where the relation states it and both are as wide as the stack pointer, a register added to a number, a number shifted or negated added to a register, a number an immediate builds or the row fixes, a number combined with an immediate, a register copied by a bitwise or with 0 (`copied_row`), and the stack pointer's own change its effect states, its value before plus the delta's operand, but where an operand names the stack pointer |
| [`access_bytes`](#access_bytes) | the bytes access `acc` of `ins` covers under `p`, 0 when the walk does not know them: its width's where that is fixed, and for one counted by a register, the elements the set's configuration hooks say the state in force fixes exactly (`config.Hooks.counted`) times its element, as a risc-v unit-stride load under the vl vsetivli set |
| [`placed`](#placed) | the extent an address of `ins` touches, from the operand that is or holds it plus the immediates of the further operands `forming` names, or the register row `base` when none, plus the access's own `offset`, named off the stack pointer when the walk knows that register's offset from it, or off a symbol's address when the sites place it there (`address_formed`), as a high part the operand's register holds and the low part a site fills in a further operand complete (`completed`), as risc-v's and aarch64's loads through a got slot |
| [`built`](#built) | the operand of the row decoded that operand `op` of the instruction walked as it was written names, field.NO_OPERAND for none: a caller names an operand of the instruction it built, which the builder may have compressed, as an access seed on `sd`'s base names `c.sdsp`'s sp |
| [`same_form`](#same_form) | whether `x` and `y` hold one part of one address |
| [`relation_sited`](#relation_sited) | whether a site fills an operand relation `rel` adds, starts from or builds its number from, whose number is no value until the link |
| [`formings`](#formings) | the registers `ins` gives a symbol's address or a part of one under `p` into `w.forming`: each its row's relations write as wide as the stack pointer, and the one register a load of a got slot alone writes, which takes the slot's symbol's address |

---

## Functions

### moves

```mach
pub fun moves(w: *Walk, p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint) err[std.allocator.Error]
```

the registers `ins` writes as a stated function of what it reads into `w.derived`, with their inputs' secrecy under
`p`, and those it gives a known value into `w.moved`: each relation of its row, whose register written holds the one
it reads plus what an operand adds where no site fills it, as the base an access writes back, the value read's
(`value_of`) moved by the number where the relation states it and both are as wide as the stack pointer, a register
added to a number, a number shifted or negated added to a register, a number an immediate builds or the row fixes, a
number combined with an immediate, a register copied by a bitwise or with 0 (`copied_row`), and the stack pointer's own change its effect states, its value before plus the delta's operand,
but where an operand names the stack pointer

### access_bytes

```mach
pub fun access_bytes(w: *Walk, p: *Point, ins: *masc.codec.Decoded, acc: *masc.core.effect.Access) u64
```

the bytes access `acc` of `ins` covers under `p`, 0 when the walk does not know them: its width's where that is
fixed, and for one counted by a register, the elements the set's configuration hooks say the state in force fixes
exactly (`config.Hooks.counted`) times its element, as a risc-v unit-stride load under the vl vsetivli set

### placed

```mach
pub fun placed(w: *Walk, p: *Point, ins: *masc.codec.Decoded, op: u8, base: u32, forming: masc.core.operand.Positions, offset: i64, length: u64, indexed: bool, touch: *Touch)
```

the extent an address of `ins` touches, from the operand that is or holds it plus the immediates of the further
operands `forming` names, or the register row `base` when none, plus the access's own `offset`, named off the stack
pointer when the walk knows that register's offset from it, or off a symbol's address when the sites place it there
(`address_formed`), as a high part the operand's register holds and the low part a site fills in a further operand
complete (`completed`), as risc-v's and aarch64's loads through a got slot. an address a register adds to, as a memory operand's index, a further operand that is no
immediate, as a risc-v stride, or an index the access states with `indexed`, as xlat's al, is placed off its base
register's value at an offset the walk does not know, and off no symbol. a memory operand written back after the
access is at its base alone. one a site fills that the sites do not place, whose number is no address until the link,
is placed nowhere

### built

```mach
pub fun built(w: *Walk, op: u8) u8
```

the operand of the row decoded that operand `op` of the instruction walked as it was written names, field.NO_OPERAND for
none: a caller names an operand of the instruction it built, which the builder may have compressed, as an access
seed on `sd`'s base names `c.sdsp`'s sp

### same_form

```mach
pub fun same_form(x: *Formed, y: *Formed) bool
```

whether `x` and `y` hold one part of one address

### relation_sited

```mach
pub fun relation_sited(w: *Walk, rel: *masc.core.effect.Relation) bool
```

whether a site fills an operand relation `rel` adds, starts from or builds its number from, whose number is no value
until the link

### formings

```mach
pub fun formings(w: *Walk, p: *Point, ins: *masc.codec.Decoded, fp: *masc.core.footprint.Footprint) err[std.allocator.Error]
```

the registers `ins` gives a symbol's address or a part of one under `p` into `w.forming`: each its row's relations
write as wide as the stack pointer, and the one register a load of a got slot alone writes, which takes the slot's
symbol's address. read where the instruction starts, once `w.touches` holds its touches

