[masc](../README.md) / [cli](README.md) / **masc**

# masc.cli.masc

the masc command line

`masc <command> [options]`, read by std.args against one root command. the
commands are one table of rows, each its command, whether it takes the mode
flags of the registered sets and what it runs, and each lives in its own
module under masc.cli.cmds, so a command is one row. masc declares its own
help, version, short flags and exit codes, kept the same as mach, mirl and
mink by hand. the mode flags are made from the sets' mode rows when the line
is read and listed after the flags of every command that takes them, so a
set's mode flag is never an edit here.

Source: [`src/cli/masc.mach`](../../../src/cli/masc.mach)

| Functions | |
| :--- | :--- |
| [`dispatch`](#dispatch) | primary entry point for the masc binary, every allocation in one heap given back whole when the command ends |

---

## Functions

### dispatch

```mach
pub fun dispatch(argc: i64, argv: **u8) i64
```

primary entry point for the masc binary, every allocation in one heap given back whole when the command ends

| Parameter | |
| :--- | :--- |
| `argc` | the number of arguments, including the program name |
| `argv` | the arguments, including the program name |
| **returns** | the command's exit code, one of masc.tool.render's |

