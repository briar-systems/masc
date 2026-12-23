[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **disassemble**

# masc.cli.cmds.disassemble

`masc disassemble`: print an object file as assembly source

Source: [`src/cli/cmds/disassemble.mach`](../../../../src/cli/cmds/disassemble.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the object file the line names printed as assembly source on stdout or to `--output`, by mink's built-in formats |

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

the object file the line names printed as assembly source on stdout or to `--output`, by mink's built-in formats

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

