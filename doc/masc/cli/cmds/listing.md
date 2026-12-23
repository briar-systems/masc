[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **listing**

# masc.cli.cmds.listing

`masc listing`: assemble a source file and print the builder's listing of it

Source: [`src/cli/cmds/listing.mach`](../../../../src/cli/cmds/listing.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the source file the line names assembled and its builder's listing printed on stdout or to `--output`, by mink's built-in formats |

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

the source file the line names assembled and its builder's listing printed on stdout or to `--output`, by mink's
built-in formats

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

