[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **isas**

# masc.cli.cmds.isas

`masc isas`: list the registered instruction sets, with the architectures
each serves and its levels

a listing, so one table under one header row on stdout at every level: a
row per set, its architectures by their names in mink's catalog, then its
levels, each read from the set's own rows, comma-joined, `-` for a list with
no members.

    arches                             levels
    riscv64,riscv32,riscv64e,riscv32e  rv32i,rv64i,rv64gc,...

Source: [`src/cli/cmds/isas.mach`](../../../../src/cli/cmds/isas.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the registered instruction sets, the architectures each serves and its levels, listed on stdout |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COMMAND` | `std.args.Command` | `args.Command{...}` |  |

## Functions

### run

```mach
pub fun run(r: *Run) masc.tool.render.Exit
```

the registered instruction sets, the architectures each serves and its levels, listed on stdout

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

