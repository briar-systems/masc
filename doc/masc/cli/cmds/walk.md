[masc](../../README.md) / [cli](../README.md) / [cmds](README.md) / **walk**

# masc.cli.cmds.walk

`masc walk`: check that a function of an object file keeps its secrets constant time

Source: [`src/cli/cmds/walk.mach`](../../../../src/cli/cmds/walk.mach)

Uses types from [`masc.tool.render`](../../tool/render.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | the function `--symbol` names in the object file the line names walked from the seeds `--secret`, `--access` and `--private` state, each instruction's timing classified under the target's state with the `--state` values set, the first secret it leaks through timing reported, by mink's built-in formats |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COMMAND` | `std.args.Command` | `args.Command{...}` | what the command line reads the command by |

## Functions

### run

```mach
pub fun run(r: *Run) masc.tool.render.Exit
```

the function `--symbol` names in the object file the line names walked from the seeds `--secret`, `--access` and
`--private` state, each instruction's timing classified under the target's state with the `--state` values set, the
first secret it leaks through timing reported, by mink's built-in formats

| Parameter | |
| :--- | :--- |
| `r` | the run, its line read against this command |
| **returns** | the command's exit code |

