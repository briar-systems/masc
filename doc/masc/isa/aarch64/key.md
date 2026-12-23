[masc](../../README.md) / [isa](../README.md) / [aarch64](README.md) / **key**

# masc.isa.aarch64.key

the aarch64 decode dispatch keys

a key is a range of an instruction's bits, read without consuming them. the
generator reads the keys from the keys topic of its aarch64 overlay
(gen/data/aarch64/keys.txt): the fields the manual's decode tables branch on
first, then every single bit, so the dispatch can split any two encodings the
fields leave together. it builds the dispatch over them and writes their
positions and names as gen_key. every a64
instruction is one 32-bit unit, so every key reads four bytes. no key reads
the context: a64's encodings mean one thing under every state, and a row the
context does not hold is refused by its requirement

Source: [`src/isa/aarch64/key.mach`](../../../../src/isa/aarch64/key.mach)

Uses types from [`masc.core.dispatch`](../../core/dispatch.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEYS` | `[39]masc.core.dispatch.Key` | `[39]dispatch.Key{...}` | the runtime keys, one per position and in its order, under the names the generator writes |

