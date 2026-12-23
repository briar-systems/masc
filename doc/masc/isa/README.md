[masc](../README.md) / **isa**

# masc.isa

the registration of instruction sets, one module per set beside this one

the registry lists every set's record, one line each, and is read by
architecture through `find`. it lives above the core because it names every
set module, and each set module builds on the core.

it also checks a target mink's catalog resolved against the set serving its
architecture: mink checks the target's spelling and rows, and masc owns the
extension names, conflicts and implications of its instruction set, so a
tool runs `check` once, right after mink's `resolve`, reads its refusal as it
reads one of `resolve`, and keeps the closed selection it gives.

The directory's root module is [`masc.isa`](../isa.md).

| Directory | |
| :--- | :--- |
| [`aarch64/`](aarch64/README.md) |  |
| [`riscv/`](riscv/README.md) |  |
| [`spirv/`](spirv/README.md) |  |
| [`wasm/`](wasm/README.md) |  |
| [`x86/`](x86/README.md) |  |

