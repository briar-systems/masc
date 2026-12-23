[masc](../README.md) / [syntax](README.md) / **alias**

# masc.syntax.alias

alias rows in both directions: the alias values of a base value, and the base value of alias values

both directions read the alias's sources, its derivation and its
exclusions, so an alias prints exactly the values it parses back to.

Source: [`src/syntax/alias.mach`](../../../src/syntax/alias.mach)

Uses types from [`masc.core.dispatch`](../core/dispatch.md), [`masc.core.operand`](../core/operand.md), [`masc.core.syntax`](../core/syntax.md).

| Functions | |
| :--- | :--- |
| [`excluded`](#excluded) | the first operand of alias `a` whose value in `alias` it excludes, field.NO_OPERAND when it excludes none |
| [`applies`](#applies) | whether alias `a` applies to the base values `base`, and its values into `alias` when it does |
| [`resolve`](#resolve) | the base values of alias `a`'s values `alias` into `base`, false when they have no base form |

---

## Functions

### excluded

```mach
pub fun excluded(a: *masc.core.syntax.Alias, alias: *masc.core.operand.Value) u8
```

the first operand of alias `a` whose value in `alias` it excludes, field.NO_OPERAND when it excludes none

### applies

```mach
pub fun applies(codec: *masc.core.dispatch.Codec, a: *masc.core.syntax.Alias, base: *masc.core.operand.Value, alias: *masc.core.operand.Value) bool
```

whether alias `a` applies to the base values `base`, and its values into `alias` when it does

### resolve

```mach
pub fun resolve(codec: *masc.core.dispatch.Codec, a: *masc.core.syntax.Alias, alias: *masc.core.operand.Value, base: *masc.core.operand.Value) bool
```

the base values of alias `a`'s values `alias` into `base`, false when they have no base form

