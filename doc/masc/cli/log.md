[masc](../README.md) / [cli](README.md) / **log**

# masc.cli.log

the stage log under -v and -vv, on stderr, in the columns of mach's log lines

a log line is a stamp, the stage, its time and what it did:

    [  0.01] target      103us  linux-x86_64
                                isa         cx8,cmov,x87,fxsr,osfxsr,mmx,sce,sse,sse2
    [  0.02] parse       2.4ms  11 lines

the stamp is the seconds since the command began, to a hundredth, in a field six wide. the stage's
label is LABEL_W columns wide and its time is right-aligned in TIME_W. under -vv the target's line
is followed by its facts, each at FACT_LEAD, the column a line's detail starts at, its key in a
column FACT_KEY_W wide and then its value.

Source: [`src/cli/log.mach`](../../../src/cli/log.mach)

Uses types from [`masc.tool.text`](../tool/text.md).

| Type | | |
| :--- | :--- | :--- |
| [`Instant`](#instant) | `def` | an instant the log measures from: absent when the clock refused the sample, so a duration measured from it is zero rather than invented |

| Functions | |
| :--- | :--- |
| [`sample`](#sample) | the instant now, or none when the clock refused |
| [`elapsed`](#elapsed) | the time since start, zero when either sample is absent |
| [`head`](#head) | a log line's lead: `at`, the time since the command began when the stage closed, the stage's label and its time `d`, each in its column; what the stage did follows, each part by `detail`, and `end` closes the line |
| [`detail`](#detail) | one part of what a stage did after its line's columns, two spaces before it, nothing for nil |
| [`end`](#end) | the end of a log line |
| [`fact`](#fact) | one of the target's facts beneath its log line: its key in a column, then its value |
| [`fact_key`](#fact_key) | a fact's lead and its key in their columns; its value and the line's end follow |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LABEL_W` | `usize` | `11` | a log line's label column and time column, and the lead in place of its stamp |
| `TIME_W` | `usize` | `6` |  |
| `STAMP_W` | `usize` | `9` |  |
| `FACT_LEAD` | `usize` | `28` | the lead of a fact beneath the target's log line, and its key's column |
| `FACT_KEY_W` | `usize` | `12` |  |

## Types

### Instant

```mach
pub def Instant: opt[std.chrono.time.Instant]
```

an instant the log measures from: absent when the clock refused the sample, so a duration
measured from it is zero rather than invented

## Functions

### sample

```mach
pub fun sample() Instant
```

the instant now, or none when the clock refused

### elapsed

```mach
pub fun elapsed(start: Instant) std.chrono.duration.Duration
```

the time since start, zero when either sample is absent

### head

```mach
pub fun head(t: *masc.tool.text.Text, at: std.chrono.duration.Duration, label: str, d: std.chrono.duration.Duration)
```

a log line's lead: `at`, the time since the command began when the stage closed, the stage's
label and its time `d`, each in its column; what the stage did follows, each part by `detail`,
and `end` closes the line

### detail

```mach
pub fun detail(t: *masc.tool.text.Text, s: str)
```

one part of what a stage did after its line's columns, two spaces before it, nothing for nil

### end

```mach
pub fun end(t: *masc.tool.text.Text)
```

the end of a log line

### fact

```mach
pub fun fact(t: *masc.tool.text.Text, key: str, value: str)
```

one of the target's facts beneath its log line: its key in a column, then its value

### fact_key

```mach
pub fun fact_key(t: *masc.tool.text.Text, key: str)
```

a fact's lead and its key in their columns; its value and the line's end follow

