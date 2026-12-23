[masc](../README.md) / [disasm](README.md) / **frames**

# masc.disasm.frames

Source: [`src/disasm/frames.mach`](../../../src/disasm/frames.mach)

| Functions | |
| :--- | :--- |
| [`labels_at`](#labels_at) | the labels at `at` of `section` written, but `skip`, operand.NO_SYMBOL for none |
| [`label_line`](#label_line) | the label of handle `h` written where it is placed, after the `.copy` of the copy whose atom its symbol starts where the object holds a copy's identity by a symbol's group and in no section of it, as mach-o's note does |
| [`frame_anchors`](#frame_anchors) | the anchors the object's frames name their functions and pointers by |
| [`frames_read`](#frames_read) | the object's frames in the order the text begins them, each checked against what the text states of it, refused for frames on a format whose table no call frame directive states, or frames that overlap |
| [`frame_tables`](#frame_tables) | the tables the frames are written to, as `.cfi_sections` names them, when the object states them |
| [`begins`](#begins) | whether a frame beginning at `at` of `section` is named by the label of handle `h`, which is written right before its `.cfi_startproc` |
| [`frame_close`](#frame_close) | the open frame's rules at `at` of section `s` written, then its `.cfi_endproc` when it ends there |
| [`frame_begin`](#frame_begin) | each frame beginning at `at` of section `s` begun: its function's label, `.cfi_startproc`, its pointers, whether it is a signal handler's and its rules there, then its end when it ends there too |
| [`next_frame`](#next_frame) | the offset of the next call frame directive of `section` before `none`: the open frame's next rule or its end, or where the next frame begins |
| [`next_label`](#next_label) | the offset of the next label of `section`, `none` when it has no more |

---

## Functions

### labels_at

```mach
pub fun labels_at(d: *Disasm, section: u32, at: u64, skip: u32)
```

the labels at `at` of `section` written, but `skip`, operand.NO_SYMBOL for none

### label_line

```mach
pub fun label_line(d: *Disasm, h: u32)
```

the label of handle `h` written where it is placed, after the `.copy` of the copy whose atom its symbol starts where
the object holds a copy's identity by a symbol's group and in no section of it, as mach-o's note does

### frame_anchors

```mach
pub fun frame_anchors(d: *Disasm, sections: u32) err[mink.base.fail.Fail]
```

the anchors the object's frames name their functions and pointers by

### frames_read

```mach
pub fun frames_read(d: *Disasm) err[mink.base.fail.Fail]
```

the object's frames in the order the text begins them, each checked against what the text states of it, refused for
frames on a format whose table no call frame directive states, or frames that overlap

### frame_tables

```mach
pub fun frame_tables(d: *Disasm)
```

the tables the frames are written to, as `.cfi_sections` names them, when the object states them

### begins

```mach
pub fun begins(d: *Disasm, section: u32, at: u64, h: u32) bool
```

whether a frame beginning at `at` of `section` is named by the label of handle `h`, which is written right before its
`.cfi_startproc`

### frame_close

```mach
pub fun frame_close(d: *Disasm, s: u32, at: u64) err[mink.base.fail.Fail]
```

the open frame's rules at `at` of section `s` written, then its `.cfi_endproc` when it ends there

### frame_begin

```mach
pub fun frame_begin(d: *Disasm, s: u32, at: u64) err[mink.base.fail.Fail]
```

each frame beginning at `at` of section `s` begun: its function's label, `.cfi_startproc`, its pointers, whether it is
a signal handler's and its rules there, then its end when it ends there too

### next_frame

```mach
pub fun next_frame(d: *Disasm, section: u32, none: u64) u64
```

the offset of the next call frame directive of `section` before `none`: the open frame's next rule or its end, or
where the next frame begins

### next_label

```mach
pub fun next_label(d: *Disasm, section: u32, none: u64) u64
```

the offset of the next label of `section`, `none` when it has no more

