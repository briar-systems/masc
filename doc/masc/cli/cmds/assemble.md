[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **assemble**

# masc.cli.cmds.assemble

`masc assemble`: assemble a source file into an object file

Source: [`src/cli/cmds/assemble.mach`](../../../../src/cli/cmds/assemble.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the source file the line names assembled into the object file `--output` names, by mink's built-in formats |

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

the source file the line names assembled into the object file `--output` names, by mink's built-in formats

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

