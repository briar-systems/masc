[masc](../README.md) / [cli](README.md) / **context**

# masc.cli.context

what every command of the masc command line shares: its run context, the
flag rows several commands take, the target its flags name, the refusals it
renders, its stage log and its results

a command writes in one output language with mach, mirl and mink: a result on
stdout for what it did, the same at every level, a log line on stderr for each
stage as it closes under -v, the target's facts under -vv, and each diagnostic
as a block with a blank line after it, written before whatever follows on
either stream. a command whose work began and did not do what was asked closes
with a `failed` result in place of its own.

Source: [`src/cli/context.mach`](../../../src/cli/context.mach)

Uses types from [`masc.asm.model`](../asm/model.md), [`masc.cli.layout`](layout.md), [`masc.cli.log`](log.md), [`masc.core.diagnostic`](../core/diagnostic.md), [`masc.core.register`](../core/register.md), [`masc.core.state`](../core/state.md), [`masc.format.dialect`](../format/dialect.md), [`masc.tool.render`](../tool/render.md), [`masc.tool.target`](../tool/target.md), [`masc.tool.text`](../tool/text.md).

| Type | | |
| :--- | :--- | :--- |
| [`Modes`](#modes) | `rec` | the registered sets' mode switches as a command lists them, each a `--[no-]x` flag |
| [`Run`](#run) | `rec` | a command line being run |
| [`Stage`](#stage) | `rec` | a stage of the command's work begun: when, and the diagnostics reported before it |
| [`Output`](#output) | `rec` | a target with the object format it is written in and that format's assembly dialect |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a run of the command line in `a` begun now, writing nothing yet |
| [`dnit`](#dnit) | give back what the run holds |
| [`ended`](#ended) | the run ended: stdout is written after all of stderr, so a blank line still owed after the last diagnostic is written when stdout holds anything |
| [`stdout`](#stdout) | where the command's product and its result go, stdout, a blank line owed after a diagnostic written first |
| [`error`](#error) | where an error is written, one diagnostic block, counted, with a blank line owed after it |
| [`warning`](#warning) | where a warning is written, one diagnostic block, counted, with a blank line owed after it |
| [`note`](#note) | where a note that stands alone is written, one diagnostic block, with a blank line owed after it |
| [`stage`](#stage-1) | a stage begun now |
| [`closed`](#closed) | under -v, the log line of the stage `s`, named `label`, closed now, `did` what it did and then the errors and warnings reported since it began |
| [`spent`](#spent) | under -v, the log line of the stage `s`, named `label`, which took `d` and closed `ago` before now, as `closed` writes it, for stages one call ran together and measured apart |
| [`begin`](#begin) | the command's work begun on `subject`, which its result names: from here a command that does not do what was asked closes with a failed result |
| [`named`](#named) | the target as a result names it, nil before mink's catalog resolved it |
| [`took`](#took) | the time since the command began, written into `t` |
| [`warned`](#warned) | the warnings the command reported, as a result's value, nil for none |
| [`result`](#result) | the result of the command's work on its subject on stdout, left out under -q |
| [`failure`](#failure) | the failed result of a command whose work began and did not do what was asked, in place of its own: its target, the errors and warnings it reported and its time, left out under -q |
| [`operand`](#operand) | the operand of the command line, which the command's bounds guarantee |
| [`verbosity`](#verbosity) | how often -v was given: 0 for none, 1 for the stage lines, 2 for the target's facts too |
| [`quiet`](#quiet) | whether -q asks for no results and no notes |
| [`memory`](#memory) | the end of a command whose storage was refused |
| [`refuse`](#refuse) | a refusal of what the line asks rendered on stderr under `code`, `message` quoting `subject` |
| [`failed`](#failed) | mink's failure `f` rendered on stderr under `code` |
| [`target_init`](#target_init) | the target the flags name opened into `t` as the `target` stage, a refusal rendered when it is not, with `t` then not held |
| [`output_init`](#output_init) | the target the flags name opened into `o` as the `target` stage, its object format and that format's dialect, a refusal rendered when they are not, with nothing then held |
| [`output_dnit`](#output_dnit) | everything `o` holds given back, its target with it |
| [`refused_part`](#refused_part) | the refusal `why` of a part of what the flags name, a syntax, mode flag, selection or format, or else of its storage |
| [`refused_source`](#refused_source) | the refusal `why` to assemble `src[0..len]`, the file `path`, one diagnostic with its cause beneath it |
| [`diagnosed`](#diagnosed) | the diagnostic `d` about `src[0..len]`, the file `path`, worded under `ctx` |
| [`load`](#load) | the file at `path` read whole into `out`, its refusal rendered and its exit returned |
| [`save_text`](#save_text) | `len` bytes of text at `data` written as the file `path`, its refusal rendered |
| [`sized`](#sized) | the size of the file at `path` as a log line's detail written into `t`, nil where it cannot be told |
| [`register_named`](#register_named) | the register of the target's set named `name` in its register file, without regard to case where the target's syntax reads registers so, a refusal rendered as none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HELP` | `std.args.Flag` | `args.Flag{...}` | the flags several commands take, each with its one meaning in mach, mirl, masc and mink |
| `OUTPUT` | `std.args.Flag` | `args.Flag{...}` |  |
| `VERBOSE` | `std.args.Flag` | `args.Flag{...}` |  |
| `QUIET` | `std.args.Flag` | `args.Flag{...}` |  |
| `TARGET` | `std.args.Flag` | `args.Flag{...}` |  |
| `ENV` | `std.args.Flag` | `args.Flag{...}` |  |
| `ABI` | `std.args.Flag` | `args.Flag{...}` |  |
| `ISA` | `std.args.Flag` | `args.Flag{...}` |  |
| `EXT` | `std.args.Flag` | `args.Flag{...}` |  |
| `CODE_MODEL` | `std.args.Flag` | `args.Flag{...}` |  |

## Types

### Modes

```mach
pub rec Modes {
    flags: *std.args.Flag;
    n:     usize;
}
```

the registered sets' mode switches as a command lists them, each a `--[no-]x` flag

| Field | Type | |
| :--- | :--- | :--- |
| `flags` | `*std.args.Flag` | the flags, as std.args reads them |
| `n` | `usize` | how many |

### Run

```mach
pub rec Run {
    a:        *std.allocator.Allocator;
    line:     *std.args.Parsed;
    modes:    *Modes;
    chosen:   *masc.tool.target.Switched;
    chose:    u32;
    target:   mink.catalog.target.Target;
    named:    masc.cli.layout.Value;
    exts:     *str;
    added:    usize;
    out:      masc.tool.text.Text;
    err:      masc.tool.text.Text;
    origin:   masc.cli.log.Instant;
    owed:     bool;
    errors:   u32;
    warnings: u32;
    subject:  str;
}
```

a command line being run

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator everything lives in |
| `line` | `*std.args.Parsed` | the command line, read against masc's commands |
| `modes` | `*Modes` | the registered sets' mode flags, for a command that takes them, nil for one that does not |
| `chosen` | `*masc.tool.target.Switched` | the mode switches the line gives, in the order the command lists them, nil until a command reads them |
| `chose` | `u32` | how many, the run's storage for `chosen` holding exactly that many |
| `target` | `mink.catalog.target.Target` | the target mink's catalog resolved from the flags, once a command has opened it |
| `named` | `masc.cli.layout.Value` | the target as a result names it, `sys-arch`, empty until mink's catalog resolves it |
| `exts` | `*str` | the extensions --ext adds, in the order the line names them, nil until a command resolves its target |
| `added` | `usize` | how many, the run's storage for `exts` holding exactly that many |
| `out` | `masc.tool.text.Text` | what goes to stdout |
| `err` | `masc.tool.text.Text` | what goes to stderr |
| `origin` | `masc.cli.log.Instant` | when the command began, which a log line's stamp and a result's time count from |
| `owed` | `bool` | whether a blank line is owed after the last diagnostic, before whatever is written next |
| `errors` | `u32` | the errors the command reported, its warnings in `warnings` |
| `subject` | `str` | what the command's work acts on, nil until it begins, as a result names it |

### Stage

```mach
pub rec Stage {
    from:     masc.cli.log.Instant;
    errors:   u32;
    warnings: u32;
}
```

a stage of the command's work begun: when, and the diagnostics reported before it

### Output

```mach
pub rec Output {
    t:       masc.tool.target.Target;
    format:  *mink.catalog.format.Format;
    dialect: *masc.format.dialect.Dialect;
}
```

a target with the object format it is written in and that format's assembly dialect

| Field | Type | |
| :--- | :--- | :--- |
| `t` | `masc.tool.target.Target` | the target, which `output_dnit` gives back |
| `format` | `*mink.catalog.format.Format` | the object format, the target system's |
| `dialect` | `*masc.format.dialect.Dialect` | its assembly dialect for the architecture |

## Functions

### init

```mach
pub fun init(r: *Run, a: *std.allocator.Allocator)
```

a run of the command line in `a` begun now, writing nothing yet

### dnit

```mach
pub fun dnit(r: *Run)
```

give back what the run holds

### ended

```mach
pub fun ended(r: *Run)
```

the run ended: stdout is written after all of stderr, so a blank line still owed after the last diagnostic is written
when stdout holds anything

### stdout

```mach
pub fun stdout(r: *Run) *masc.tool.text.Text
```

where the command's product and its result go, stdout, a blank line owed after a diagnostic written first

### error

```mach
pub fun error(r: *Run) *masc.tool.text.Text
```

where an error is written, one diagnostic block, counted, with a blank line owed after it

### warning

```mach
pub fun warning(r: *Run) *masc.tool.text.Text
```

where a warning is written, one diagnostic block, counted, with a blank line owed after it

### note

```mach
pub fun note(r: *Run) *masc.tool.text.Text
```

where a note that stands alone is written, one diagnostic block, with a blank line owed after it

### stage

```mach
pub fun stage(r: *Run) Stage
```

a stage begun now

### closed

```mach
pub fun closed(r: *Run, s: *Stage, label: str, did: str)
```

under -v, the log line of the stage `s`, named `label`, closed now, `did` what it did and then the errors and warnings
reported since it began

### spent

```mach
pub fun spent(r: *Run, s: *Stage, label: str, d: std.chrono.duration.Duration, ago: std.chrono.duration.Duration, did: str)
```

under -v, the log line of the stage `s`, named `label`, which took `d` and closed `ago` before now, as `closed` writes
it, for stages one call ran together and measured apart

### begin

```mach
pub fun begin(r: *Run, subject: str)
```

the command's work begun on `subject`, which its result names: from here a command that does not do what was asked
closes with a failed result

### named

```mach
pub fun named(r: *Run) str
```

the target as a result names it, nil before mink's catalog resolved it

### took

```mach
pub fun took(r: *Run, t: *masc.cli.layout.Text) str
```

the time since the command began, written into `t`

### warned

```mach
pub fun warned(r: *Run, t: *masc.cli.layout.Text) str
```

the warnings the command reported, as a result's value, nil for none

### result

```mach
pub fun result(r: *Run, v: masc.cli.layout.Verb, fields: *masc.cli.layout.Field, n: usize)
```

the result of the command's work on its subject on stdout, left out under -q

| Parameter | |
| :--- | :--- |
| `r` | the run, its work begun |
| `v` | what was done |
| `fields` | the result's fields in the order they show, n of them |

### failure

```mach
pub fun failure(r: *Run)
```

the failed result of a command whose work began and did not do what was asked, in place of its own: its target, the
errors and warnings it reported and its time, left out under -q

### operand

```mach
pub fun operand(r: *Run) str
```

the operand of the command line, which the command's bounds guarantee

### verbosity

```mach
pub fun verbosity(r: *Run) usize
```

how often -v was given: 0 for none, 1 for the stage lines, 2 for the target's facts too

### quiet

```mach
pub fun quiet(r: *Run) bool
```

whether -q asks for no results and no notes

### memory

```mach
pub fun memory(r: *Run) masc.tool.render.Exit
```

the end of a command whose storage was refused

### refuse

```mach
pub fun refuse(r: *Run, code: str, message: str, subject: str) masc.tool.render.Exit
```

a refusal of what the line asks rendered on stderr under `code`, `message` quoting `subject`

| Parameter | |
| :--- | :--- |
| `r` | the run |
| `code` | the refusal's code, as `cli.flag_missing` |
| `message` | what was refused |
| `subject` | what it is about, quoted after the message |
| **returns** | render.USER |

### failed

```mach
pub fun failed(r: *Run, code: str, f: mink.base.fail.Fail) masc.tool.render.Exit
```

mink's failure `f` rendered on stderr under `code`

| Parameter | |
| :--- | :--- |
| `r` | the run |
| `code` | the refusal's code, as `io.read` |
| `f` | the failure |
| **returns** | the exit the failure calls for (`render.exit_of`) |

### target_init

```mach
pub fun target_init(r: *Run, t: *masc.tool.target.Target) opt[masc.tool.render.Exit]
```

the target the flags name opened into `t` as the `target` stage, a refusal rendered when it is not, with `t` then not
held

### output_init

```mach
pub fun output_init(r: *Run, o: *Output) opt[masc.tool.render.Exit]
```

the target the flags name opened into `o` as the `target` stage, its object format and that format's dialect, a
refusal rendered when they are not, with nothing then held

### output_dnit

```mach
pub fun output_dnit(o: *Output)
```

everything `o` holds given back, its target with it

### refused_part

```mach
pub fun refused_part(r: *Run, why: mink.base.fail.Fail) masc.tool.render.Exit
```

the refusal `why` of a part of what the flags name, a syntax, mode flag, selection or format, or else of its storage

### refused_source

```mach
pub fun refused_source(r: *Run, path: str, src: *u8, len: usize, why: *masc.asm.model.Refusal)
```

the refusal `why` to assemble `src[0..len]`, the file `path`, one diagnostic with its cause beneath it

### diagnosed

```mach
pub fun diagnosed(r: *Run, code: str, path: str, src: *u8, len: usize, ctx: *masc.core.state.Context, d: *masc.core.diagnostic.Diagnostic)
```

the diagnostic `d` about `src[0..len]`, the file `path`, worded under `ctx`

### load

```mach
pub fun load(r: *Run, path: str, out: *std.collections.vector.Vector[u8]) masc.tool.render.Exit
```

the file at `path` read whole into `out`, its refusal rendered and its exit returned

### save_text

```mach
pub fun save_text(r: *Run, path: str, data: *u8, len: usize) masc.tool.render.Exit
```

`len` bytes of text at `data` written as the file `path`, its refusal rendered

### sized

```mach
pub fun sized(t: *masc.cli.layout.Text, path: str) str
```

the size of the file at `path` as a log line's detail written into `t`, nil where it cannot be told

### register_named

```mach
pub fun register_named(r: *Run, t: *masc.tool.target.Target, name: str) opt[masc.core.register.Id]
```

the register of the target's set named `name` in its register file, without regard to case where the target's syntax
reads registers so, a refusal rendered as none

