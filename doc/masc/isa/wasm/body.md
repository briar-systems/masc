[masc](../../README.md) / [isa](../README.md) / [wasm](README.md) / **body**

# masc.isa.wasm.body

a wasm function body's instructions, read from their text and encoded in the stream's order

a body is instructions in the plain form, its immediates after its mnemonic up to the next instruction, or folded,
`(` an instruction and its operands `)` (WebAssembly Specification release 3.0, tag wg-3.0, 6.3-text.instructions,
Tfoldedinstr). a folded plain instruction's operands are folded instructions, encoded before it. a folded block,
loop or try_table is its head, its body and an `end`, and a folded if its conditions, its head, `(then ...)` and an
optional `(else ...)`, each arm's instructions in turn, and an `end`. a plain `end` or `else` may repeat the label
its block took, which must be the innermost, and a plain `else` is encoded whether or not its arm holds an
instruction, so a body's plain text reads back to the bytes it was printed from. a folded `(else)` of no instructions
is not: the binary reads an `if` with no `else` as one whose second arm is empty (WebAssembly Specification release
3.0, tag wg-3.0, 5.3-binary.instructions.spectec).

each instruction is read by the set's syntax over its own text, encoded by the codec and observed by the stream,
so a label's name resolves to its depth, a local to its index and a type use to its type. the reader owns the order:
what the text folds is encoded in the order the stream holds it.

Source: [`src/isa/wasm/body.mach`](../../../../src/isa/wasm/body.mach)

Uses types from [`masc.core.diagnostic`](../../core/diagnostic.md), [`masc.core.dispatch`](../../core/dispatch.md), [`masc.core.field`](../../core/field.md), [`masc.core.mode`](../../core/mode.md), [`masc.core.state`](../../core/state.md), [`masc.core.syntax`](../../core/syntax.md), [`masc.isa.wasm.text`](text.md).

| Type | | |
| :--- | :--- | :--- |
| [`Reader`](#reader) | `rec` | what a body reads with: the text, its codec, the context whose stream holds the module, and storage for each instruction's values |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a reader of the bodies of `text`, its stores and fixups in `a`, which `dnit` gives back |
| [`dnit`](#dnit) | give back the stores and fixups `b` holds |
| [`instruction`](#instruction) | whether the atom `t` is an instruction's mnemonic, so `(` and it start a folded instruction |
| [`sequence`](#sequence) | the instructions at the lexer, plain and folded, up to the `)` around them, which is left for the caller |
| [`function`](#function) | a function's instructions at the lexer, up to the `)` that closes the function, which is left for the caller, and the `end` its body takes, every block it opened closed |
| [`expression`](#expression) | a constant expression's instructions at the lexer, as a global's initializer or a segment's offset, up to the `)` around them, which is left for the caller, and the `end` it takes |
| [`folded_expression`](#folded_expression) | a constant expression of the one folded instruction at the lexer, as an element segment's item, and its `end` |
| [`imply`](#imply) | the types the type uses of the instructions at the lexer imply, up to the `)` around them, added to the stream in the order the text gives them, the lexer left where it was |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOT_AN_INSTRUCTION` | `str` | `"expected an instruction"` | the refusals of a function's body and of a constant expression |
| `NO_THEN` | `str` | `"folded if without its then arm"` |  |
| `NOT_CLOSED` | `str` | `` "expected `)`" `` |  |
| `UNCLOSED_BLOCK` | `str` | `"block not closed by the end of its function"` |  |
| `OTHER_LABEL` | `str` | `"label is not the innermost block's"` |  |
| `BROKEN_TEXT` | `str` | `"malformed text"` |  |

## Types

### Reader

```mach
pub rec Reader {
    text:   *u8;
    origin: masc.core.diagnostic.Position;
    codec:  *masc.core.dispatch.Codec;
    ctx:    *masc.core.state.Context;
    modes:  masc.core.mode.State;
    stores: masc.core.syntax.Stores;
    fixups: std.collections.vector.Vector[masc.core.field.Fixup];
    datas:  bool;
}
```

what a body reads with: the text, its codec, the context whose stream holds the module, and storage for each
instruction's values

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `*u8` | the module's text |
| `origin` | `masc.core.diagnostic.Position` | the position its first byte is at |
| `codec` | `*masc.core.dispatch.Codec` | the set's codec |
| `ctx` | `*masc.core.state.Context` | the context, its stream the module's |
| `modes` | `masc.core.mode.State` | the assembler modes, none for wasm |
| `stores` | `masc.core.syntax.Stores` | what each instruction is read into, grown to what the largest takes |
| `fixups` | `std.collections.vector.Vector[masc.core.field.Fixup]` | what the codec appends, which no wasm field makes |
| `datas` | `bool` | whether an instruction read names a data segment, which the binary counts before the code that names it |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, text: *u8, origin: masc.core.diagnostic.Position, codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context) Reader
```

a reader of the bodies of `text`, its stores and fixups in `a`, which `dnit` gives back

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the reader's storage |
| `text` | the module's text, which the reader borrows |
| `origin` | the position the text's first byte is at |
| `codec` | the set's codec |
| `ctx` | the context, its stream the module's |
| **returns** | the reader |

### dnit

```mach
pub fun dnit(b: *Reader)
```

give back the stores and fixups `b` holds

### instruction

```mach
pub fun instruction(b: *Reader, t: masc.isa.wasm.text.Token) bool
```

whether the atom `t` is an instruction's mnemonic, so `(` and it start a folded instruction

### sequence

```mach
pub fun sequence(b: *Reader, l: *masc.isa.wasm.text.Lexer, out: *std.collections.vector.Vector[u8]) err[masc.core.diagnostic.Diagnostic]
```

the instructions at the lexer, plain and folded, up to the `)` around them, which is left for the caller

### function

```mach
pub fun function(b: *Reader, l: *masc.isa.wasm.text.Lexer, out: *std.collections.vector.Vector[u8]) err[masc.core.diagnostic.Diagnostic]
```

a function's instructions at the lexer, up to the `)` that closes the function, which is left for the caller, and
the `end` its body takes, every block it opened closed

### expression

```mach
pub fun expression(b: *Reader, l: *masc.isa.wasm.text.Lexer, out: *std.collections.vector.Vector[u8]) err[masc.core.diagnostic.Diagnostic]
```

a constant expression's instructions at the lexer, as a global's initializer or a segment's offset, up to the `)`
around them, which is left for the caller, and the `end` it takes

### folded_expression

```mach
pub fun folded_expression(b: *Reader, l: *masc.isa.wasm.text.Lexer, out: *std.collections.vector.Vector[u8]) err[masc.core.diagnostic.Diagnostic]
```

a constant expression of the one folded instruction at the lexer, as an element segment's item, and its `end`

### imply

```mach
pub fun imply(b: *Reader, l: *masc.isa.wasm.text.Lexer) err[masc.core.diagnostic.Diagnostic]
```

the types the type uses of the instructions at the lexer imply, up to the `)` around them, added to the stream in
the order the text gives them, the lexer left where it was. a module's reader takes them with the type uses of its
fields, so a type a body implies is numbered where the body is

