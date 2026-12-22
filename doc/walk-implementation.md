# Walk implementation

the constant-time walk reads an encoded function through the set's decode
dispatch and follows secrecy from the seeds the caller gives through
registers and memory extents by each row's footprint, refusing a secret
that reaches a control transfer, an address or an input a row's timing
depends on (`masc.core.ct`). it reads under the context the function runs
under, since that is what decides a conditional row: the selection and
state the caller compiled for, as aarch64 code that sets dit in its
prologue or an `__arm_streaming` function. a set whose timing is `none`
refuses before any walk, and one whose timing is not guaranteed is walked
as any other but asked no row's latency, and code it clears is answered
unguaranteed (`ct.required`).

secrecy is held per register row of the set's file and per memory extent.
a row is secret when some bit of it may hold a secret, so every row sharing
storage with a secret is: a seed or a write taints each row overlapping the
register it names, as the file's rows state the relation
(`register.overlapping`), and a read asks its own row alone. a tuple holds
no storage of its own, so the walk keeps no secrecy for it and asks its
members for it, as it reads a pair's operand through both halves. a write leaves
a row it overwrites holding what it writes, as eax's write zeroing the rest
of rax or w0's of x0, and adds its secret to a row it overlaps and leaves
part of, as al's within rax or a lane's within its vector register, whose
version of its value it moves either way.
a general register's bank, its widest row and the rows lying within it, is
held byte by byte (`index_banks`), and each row's bit is whether any of its
bytes may hold a secret. a write a relation states each byte of (moves,
loads and stores of each width, extensions, shifts and rotates by a constant,
byte swaps, bitfields and bitwise ops with a constant, `spreads`) carries
each byte where it puts it, and a register xored with itself, or and with
its own complement, writes public zero bytes, as it writes a row held whole
public (`self_zeroed`). any other write makes every byte it writes secret
where its value is, and the bytes of the bank it leaves are as a row's write
leaves them. a read of a row asks its own bytes alone, so a narrow compare of
a public byte reads no secret.
an extent is named by the register its address is formed from, the version
of that register's value, an offset and a length, so two extents are known
apart only when both are of one version of one register and do not
overlap, and every other pair may alias. an address a register adds to, as
an index, an aarch64 register offset or a risc-v stride, is named off its
base register's value at an offset the walk does not know: as an offset off
a base stays within its object, it may alias every extent off the same value
and none it could not before, and holds none whole, so it neither makes one
public nor overwrites one. an address written back after the access is at
its base alone.

the walk follows the stack pointer, the register the canonical frame address
of the architecture the context enters is stated from, as an offset from
its value on entry, and every register as wide as it as the same: each holds
a known offset from it or none. a row's relation (`query.affine`) writing a
register as wide from one of a known offset makes the written one's known,
as sub sp, sp, #16, mov x29, sp or lea rbp, [rsp + 8], and so does the stack
pointer's own change a row states (`effect.Stack`), as push and pop. every
other write leaves the rows it reaches of no known offset, as an alloca's
sub sp, sp, a0 or a write of esp within rsp, two paths joining with
different offsets leave none, and a call leaves none anywhere but in the
registers its model preserves, so the offsets a loop reaches are finite. an extent addressed through a register
of a known offset is named off the stack pointer's value on entry, its
offsets added, so a frame slot stays one extent however the prologue moves
sp and fp, and an access provably clear of every secret one is not aliased.
one through a register of no known offset falls back to its version.
a register as wide as the stack pointer stored whole to a private frame slot
the walk places exactly, and loaded whole from it again, holds the value it
was stored with where that is a number or a register's value on entry, as a
pointer argument spilled across calls and reloaded: a private slot is reached
only by accesses the walk places exactly in the frame, so every write of it
between is one the walk sees, which leaves it carrying nothing, as does any
write of an inline block the walk does not place exactly in the frame.
an extent addressed by a symbol is named off the symbol's address, so a
global stays one extent wherever its address is formed. the walk reads the
address a symbol forms from the sites the caller gives, the fixups its
builder left in the code, never from a mnemonic: each site's fixup kind
states the part of the address its field holds (`fixup.Part`), and its
relocation kind whether it reaches the symbol through its got slot and
whether a low part names the instruction of its high part. a register a
row's relation forms from a site's operand holds that part, as auipc's
pcrel_hi20, adrp's page or x86 lea's rip-relative address, a low part added
to a register holding the matching high part completes the address, as
addi's pcrel_lo12 naming the auipc or a load's :lo12:, wherever in the code
the two are, a copy or an immediate added carries it, and a load of a got
slot leaves the symbol's address. paths joining with different addresses
leave none, and an address the sites do not place is placed as any other.
the caller's symbol handles name objects known apart, and an offset off one
stays within its object, as a compiler's code does. an extent off a register
may be a global's bytes, so an access placed off a symbol may alias it,
unless the walk places it in the frame, off the stack pointer's value on
entry, which is no global, or the producer states it holds none
(`Extent.no_global`), as of a copy the caller's frame holds of an argument
passed by reference, a trusted claim as the seeds and call models are.
a secret stored where the address is not known, or anything secret at a
call, whose callee the walk does not read, may be anywhere afterwards,
but in the memory the call's model keeps.
only a store of no secret to bytes the walk places exactly, off one
register's value at an offset and of a length it knows, makes those bytes
public again, since a store the walk cannot place exactly may miss the
secret it would overwrite, and a later secret stored where it may alias
them takes them back. a store that may leave any of its bytes as they were
(`operand.KEEP`), as an opmasked, a predicated or a string store, or a
store-exclusive or `sc` that may fail, only ever adds secrecy: it makes no
byte public, counts none as written and leaves a slot no value a later load
takes. the walk does not follow the status a store-exclusive writes, so a
retried one that stores a public value over a secret leaves the slot secret. a global's bytes stay as its seed says. data the program never writes, as a
constant pool's (`Site.constant`), holds only what a seed of its own symbol
says, whatever any store or call does, and a symbol's got slot, which the
loader fills before the code runs and no store of the code reaches, holds
the symbol's address alone. a register's version is
the offset of the instruction that last wrote it, or of the join that
merged two, so the states a loop reaches are finite and the worklist over
instruction starts reaches a fixed point. the walk keeps a state of its own
only where control may arrive from more than one place: the entry, an
instruction a jump, branch or catch reaches, and one two instructions fall
into. a straight run between them is walked in one state changed in place,
so the walk's storage grows with the places control joins, not with the
instructions, and the worklist takes the lowest offset first, so a join
laid out after the paths into it is walked once they have reached it. a
conditional jump whose row states the comparison it is taken by goes only
the way it goes where the walk knows the numbers both registers hold, so a
path no execution takes, as a counted loop's exit on its first test, is not
walked from that state. a number of a register narrower than 64 bits, as
rv32's, is held sign-extended from its width, and an operation that moves
bits down, as a right shift, reads that width alone, so its low bits are
exact. the jump's own reads are checked either way.

an access the walk places off no symbol and in no frame slot, as a load
through a pointer parameter or one a typed stream pops the address of, may
reach memory the walk's caller never saw, as memory its own caller holds a
secret in, so what it reads holds a secret unless the producer states what
it reads, as its secrecy types state a pointer's pointee: an access seed,
naming the instruction's offset and the access by its operand or by its
position in the footprint. what such an access reads then holds a secret
only when its seed says so, so the value a load writes or pushes, or the old
value an atomic read-modify-write or compare-exchange returns, takes the
seed's secrecy joined with the rest of what the instruction reads. a store
follows its seed wherever it writes, placed or not: a secret stored where
the seed states none is refused, worded `ct.STORED`, and one where it states
a secret is placed as any other store, so no secret enters memory its type
states public and a read stated public never meets one. an access with no
seed reads a secret, but where a declassify point made what it reads
public, and a read the walk places off a symbol or in the frame follows its
extents, whatever its seed states. so a function the walk accepts
takes every byte it reads outside its frame and its module's globals as its
accesses state, the obligation a caller's model of it (`Call.stated`) rests
on.

the producer may state a private frame extent, its own slot whose address
never escapes, named off the stack pointer's value on entry as the walk
names every frame slot, so it holds at every instruction however the
prologue moves sp and fp. no pointer from outside the function reaches a
fresh frame whose addresses never escaped, and no callee, which was never
given them, reads or writes it, so no access the walk does not place in the
frame aliases a private extent. a secret stored where the address is not
known, a call's memory it does not keep, a secret at any address after a
call, or an extent held off another register's version or a symbol leaves
a private extent holding its own secrecy, a load the walk does not place
reads none of it, where no access seed decides, and a call's join takes
nothing from it. an access the walk places exactly in the frame, off the
stack pointer's value on entry at an offset it knows, follows the extent
rule, private or not, and one in the frame at an offset it does not know,
as through an index, reaches no private extent. one at an offset it knows
but of a length it does not, as a string store's of a count in a register,
reaches a private extent only where it starts within it. the obligation is the
producer's: every access to a private slot is formed from the stack pointer
by offsets the walk follows, a private slot is never reached through an
indexed address or by an access of a length the walk does not know that
starts outside it, and its address is never stored, passed to a call,
returned or formed where the walk loses its offset. with no private extent
stated the walk is as it is without the rule.

the producer may state each frame local whose address escapes, its own slot,
one object: an access whose address an index decides, off a base whose value
and whose address before the index both lie within one local, lies within
that local (`anchored`), as an offset off a base stays within its object.
each range of a local its type lays out as public is a typed frame extent
(`Seed.typed`): no statement types any byte of it secret. a pointer to it is
of a type stating its storage public, which never casts to one stating it
secret, so a store a statement types secret never reaches it, a trusted
callee handed such a pointer stores no secret through it, as its own walk
refused that, and a callee the model does not trust follows the type system.
so a secret at an address the walk does not place in the frame, every store
of machine code that puts one there typed secret (`ct.UNSTATED`), and the
writes of any call leave a typed extent holding what it held, the walk's own
stores placed in the frame still followed. every other byte of a stated local
is of a secret type. a secret at an address no statement types reaches a
typed extent as any other extent from then on. the obligation is the
producer's, as for a private extent.

an inline block's access the walk places in the frame reaches only the
function's own frame below the stack pointer's value on entry, at an offset
and of a length the walk knows: its address is the block's, which may reach
past the function's frame into its caller's by stack pointer arithmetic, so
any other is taken as placed nowhere, what it reads holding a secret and a
secret stored there refused. the producer states which instructions are an
inline block's (`Seed.inline`), every one of each block. in code of a typed
stream the walk places an inline block's access nowhere, so a secret one of
its instructions stores is refused, as nothing states what memory a block may
write a secret to.

secrecy leaves a value only where the caller declares it public, at a
declassify point: an instruction offset, a side and a place, as the
trap guard before a division makes its condition public. a point before an
instruction makes the place public as that instruction reads it, so what
the instruction decides and writes from it is public, and the state after
it keeps the place's own secrecy unless the instruction writes it. a point
after an instruction makes the place it writes hold no secret from there
until it is written again, memory until a secret may be stored where it is.
a point on a register row makes public with it the rows lying within it,
and after a write the rows that write overwrites, as a point after a write
of eax makes rax public, while a row holding more than it keeps its secret.
a point is applied each time its instruction is walked, so one inside a
loop holds on every pass to the fixed point, and one on a path into a join
reaches the join only on that path, merged there with what the others hold.
a point never changes a row's class. a point at an offset where no
instruction the walk reaches starts, or naming a place its instruction does
not read before it or write after it, is answered unread.

a secret enters only through the seeds, and an instruction may leave one
that nothing it reads holds, as a call of a callee given nothing secret
returning a value the producer declares secret, or a load the walk places
in the frame or off a symbol. a written seed states it, mirroring a point
after an instruction: an offset and a place the instruction writes, which
holds a secret each time the walk reaches it, past the row's effect, a
call's model and any point at the offset, so it overrides what those leave.
a register taints every row overlapping it as a write does, and memory is
held as a secret store's. a call writes what the walk holds it may: every
row but those its model preserves, and every extent its model writes or does
not keep. a seed at an offset where no instruction the walk reaches starts,
or naming a place its instruction does not write, is answered unread.

a call is walked through the callee's model its caller states for the call
site (`Call`), a trusted claim, and with none every register and every
address is secret after it when anything is before it. the model's join is
whether its argument registers, the memory it names read or any memory it
does not keep may hold a secret. the registers it preserves keep what they
held, the stack pointer what it held before the call instruction, as the
callee's return undoes what the call pushes, the registers it writes take
the join, and those it states neither are as with no model. whatever the
join, every byte it does not keep may hold one after it, globals included,
and so does every extent it writes, as a callee reaches secret storage
through the pointers it is handed or reads. a secret reaching the callee through an
argument register or a read extent the model does not state it accepts, or
through memory it does not keep and no accepted read holds, refuses the call,
worded `ct.UNCHECKED`, so a callee not checked constant time accepts none, and
`ct.UNDECLARED` where the model states its callee checked, whose declaration
then states public what the secret reached.
a secret at an address the walk does not place, or in an extent it places
off a register's value and neither in the frame nor off a symbol, or within
a secret global (`typed_held`), that every statement of it types secret is
not one: a store of machine code there is stated secret or
refused, and a trusted callee's own walk checked its stores so, so it sits
in storage of a secret type, which any callee reaches through that type
alone, as it reaches what such storage held before the function began. a
byte of a stated local no typed extent holds is such storage
(`typed_parts`), and a call the model does not trust is joined only by a
secret it would be refused for, its result pieces secret where its
declaration states them.
a model may claim its callee reads memory it does not keep only through
accesses its own walk takes the stated secrecy of (`Call.stated`): a secret
at any address or in a held extent it neither keeps nor names read then
joins the call and is accepted, never refused, so a secret join leaves it
and everything the callee may write secret after the call. its arguments
and reads join and refuse as any model's. the claim is the producer's, of
the same proof as acceptance, a callee checked constant time against that
obligation, and the walk does not check it.
a supervisor's entry, as a system call or a hypercall, is a callee with no
model that reads the registers the set states for it (`set.Arch.gates`), so
a secret in any of them is refused, worded `ct.UNCHECKED`. neither it nor a
call preserves a configuration state the set says a callee may change, as
risc-v's `vl` and `vtype`, which the walk then does not know.
a jump that may leave the function with no model, conditional or not, and a
machine set's last instruction that runs on past the code are refused in the
same words when anything is secret, since the walk cannot tell which registers
they hand on. a call that ends the code is taken never to return.
a tail call ends its path, its target not followed as no call's is, once
what chooses its callee is checked as any transfer's target is. it is a jump
whose row states a function as its target, as wasm return_call, or past the
code's ends, or one a model or a site (`Site.leaves`) states it of, as one
row of a machine set jumps within a function and out of it. a model at an
offset where no call or tail call the walk reaches
starts, or one naming a register the file has no row of, writing one it
preserves or reading zero, preserving no stack pointer, or accepting what it
does not name read, or naming a popped value past what its call pops, is
answered unread.

code of a typed stream passes its values on an operand stack and in the
entries of its index spaces, as wasm's locals and globals, and nests its
control in blocks a branch names by depth. the walk first reads such code
once in its own order, as the stream's readers do, observing each
instruction on the stream the context holds, which the caller has entered
into the function the code is the body of. that read resolves through the
stream's hooks how many values each type of each signature stands for under
the labels open there, and matches each block's opening with its split and
its close by the structure the effects state, so a branch to a block goes to
its close, or a loop's to its start. secrecy is then held per value of the
operand stack, the bottom first, and per index space entry, and follows the
signatures and the footprints: a value an instruction pops at a depth its
effect names is an address, a count of elements, a condition or what chooses
a target, a branch carries the values its label's type names down to its
block's height, a block's params pass into it as they are, an entry written
through an operand takes what is written, and every value an instruction
pushes takes whether anything it reads is secret. control joins only at one
height of the stack. a call with no model leaves what it pushes, every entry
and every address secret when anything is, and a value pushed as the
polymorphic stack ends the code control reaches there.

a call of a typed stream is modeled as one of machine code is, the same record
under the same claims, but a stream has no registers: the row's signature
states what the call pops, so every value of it is an argument the model need
not name, and one holding a secret joins the call, refusing it worded
`ct.UNCHECKED` unless the model accepts that position (`Call.accepted_popped`). an
entry of a space the set states as a function's own (`stream.Hooks.locals`) and
the stack below what the call pops are out of any callee's reach, so they keep
what they hold whatever the model says. what the call pushes is public or
secret as the results state the depth it takes (`Results.stack`), and takes
the join where they state none. every other entry is memory a callee reaches, as wasm's globals: one
holding a secret joins the call, refusing it unless the model states its
callee's reads. a callee a model states is checked constant time, and its own
walk refuses a secret it leaves in such an entry where it returns (`ct.FIXED`),
so a join leaves none there. the memory of
a stream is linear and an access is placed nowhere unless the producer places
it in the frame (an `Origin.base` within seed, below), so an extent of a model
may be off a local's value (`Extent.entry`), standing where a machine extent is
off a register's. such an extent is known only while the local holds that value:
a write of the local leaves what was held off it at an address the walk does not
place, and what a model kept or a point made public off it known no longer, so
the local needs no version, and a join of two paths holds each path's extents
off the value the local has on that path. an access the producer places in the
frame (`Seed.within` off `Origin.base`) is held off the local holding the frame's base the same
way, and that local's extents are the frame (`in_frame`): a secret stored
there is held there and not anywhere, a call's model keeps it as it keeps a
machine frame, and a read of it no store of the function wrote and no access
seed states holds a secret. a store's secrecy is stated by its access seed as
in machine code, so a secret stored where neither a placement nor a seed
states is refused (`ct.UNSTATED`), and a trusted callee leaves a secret only
in storage a statement types secret, as a machine callee does.

a catching block's clauses are edges from what raises in its body, a throw or
a call, whose callee may, to the labels they name. every clause of every
catching block open around it is reached, out to the first that takes every
throw: which clause takes a tag is the runtime's, as two imported tags may be
one, so none is ruled out. each edge cuts the stack to the label's block and
leaves the clause's values, each secret when anything the raising instruction
reads is, what it left in the entries and memory going with it. an exception
held in a value is one value, so one holding a secret is secret whole, and
what it decides where it is thrown from there is a secret choice of target.
