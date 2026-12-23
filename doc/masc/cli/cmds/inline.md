[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **inline**

# masc.cli.cmds.inline

`masc inline`: read a file as one inline assembly block and write it as an object file

Source: [`src/cli/cmds/inline.mach`](../../../../src/cli/cmds/inline.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the file the line names read as one inline assembly block, its operands placed as `--operand` declares them, and written as the object file `--output` names, by mink's built-in formats |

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

the file the line names read as one inline assembly block, its operands placed as `--operand` declares them, and
written as the object file `--output` names, by mink's built-in formats

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

