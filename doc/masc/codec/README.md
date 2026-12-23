[masc](../README.md) / **codec**

# masc.codec

the encode and decode walks over a row's fields, and decode dispatch

encoding admits each operand value into its encoded parts, refusing what
the row does not admit, then walks the fields in order and lets each kind
write its piece. decoding walks the same fields reading, then turns the
deposited parts back into values. both read one description, so they agree
by construction, and both refuse the forms a row's register constraints
reserve. a refused encode leaves the stream and the fixups as they
were, so a builder can try a mnemonic's rows in preference order.
decode finds its row through the codec's dispatch.

The directory's root module is [`masc.codec`](../codec.md).

| Module | |
| :--- | :--- |
| [`narrow`](narrow.md) | a view a source dialect scopes for the statements after it: a selection narrowed from another, its context and its view of the register file |

