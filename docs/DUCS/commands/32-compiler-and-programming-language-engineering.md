# Compiler and Programming Language Engineering

Use these prompts for language design, compilers, interpreters, runtimes, and language tooling. Make semantics explicit before optimizing. Preserve a reference implementation or executable specification where practical.

## /language-design-semantics

Act as a programming-language designer. Define the language's goals, non-goals, syntax, static/dynamic semantics, evaluation order, mutability, error model, module system, concurrency model, memory model, and interoperability. Compare complexity and user benefit before adding features. Write a concise language specification with examples, edge cases, compatibility policy, and conformance criteria.

## /lexer-parser-grammar

Design a lexer and parser from a documented grammar. Specify tokenization, precedence, associativity, ambiguity resolution, source locations, Unicode policy, comments, whitespace, error recovery, and incremental parsing needs. Choose recursive descent, Pratt, LR, PEG, or generated parsing based on grammar evidence. Add golden tests, malformed-input tests, fuzz cases, and grammar ambiguity checks.

## /ast-hir-mir-ir-design

Design compiler representations from syntax tree through typed/high-level IR, lowered IR, and target IR. Define invariants, ownership of source spans, symbol identity, control-flow representation, SSA policy, type information, and debug metadata. Keep transformations explicit and verifiable. Document lowering boundaries and ensure diagnostics can map back to original source.

## /type-system-and-inference

Specify type checking, inference, generics, traits/interfaces, subtyping, variance, effects, nullability, and error recovery. Define soundness goals and intentional escape hatches. Avoid confusing inference convenience with runtime guarantees. Build positive/negative conformance suites, ambiguity tests, diagnostic snapshots, and compile-time resource limits.

## /ownership-borrowing-lifetimes

Design or audit ownership, borrowing, aliasing, lifetimes, regions, escape analysis, and destruction semantics. State the safety invariants and how the compiler enforces them. Cover closures, async suspension, FFI, interior mutability, pinning, and unsafe escape hatches if applicable. Do not claim memory safety without a documented model and adversarial tests.

## /compiler-optimization-passes

Create a pass pipeline with explicit preconditions, postconditions, analyses, invalidation rules, and debugability. Consider constant folding, dead-code elimination, inlining, loop transforms, vectorization, escape analysis, and link-time optimization only where supported. Preserve semantics, overflow rules, floating-point behavior, and debug information. Use differential tests and benchmark suites with optimization disabled/enabled.

## /code-generation-and-abi

Engineer code generation for target architectures and ABIs. Define calling conventions, stack layout, register allocation, relocation, object format, symbol visibility, TLS, exception/unwind behavior, alignment, and platform runtime requirements. Validate emitted code with disassembly, ABI tests, cross-toolchain tests, and execution on supported targets. Never infer ABI compatibility from successful linking alone.

## /interpreter-vm-runtime

Design an interpreter or virtual machine with bytecode format, verifier, dispatch model, stack/register layout, garbage collection or ownership, exceptions, host calls, and resource limits. Version bytecode and define compatibility. Sandbox untrusted programs with capability-based host APIs, fuel/time limits, memory bounds, and deterministic failure behavior. Test malformed bytecode and denial-of-service inputs.

## /jit-aot-compilation

Choose JIT, AOT, or tiered compilation using startup, throughput, code size, portability, security, and deployment constraints. Define compilation thresholds, cache keys, invalidation, deoptimization, profiling feedback, executable-memory policy, and fallback behavior. Measure cold start and steady state separately. Never enable writable-and-executable memory without a platform-specific security review.

## /linker-loader-and-packaging

Design linking and loading across static/dynamic libraries, symbol resolution, relocations, dependency search paths, rpaths, plugins, and package layouts. Cover versioning, reproducible builds, platform signing, loader errors, and supply-chain provenance. Test clean machines and minimal runtime images; document runtime dependencies and licensing.

## /compiler-diagnostics-and-tooling

Build diagnostics with stable codes, severity, primary/secondary spans, suggestions, machine-readable output, localization, and structured fix-its. Integrate formatter, linter, formatter-on-save, language server, debugger, and documentation generation. Keep diagnostics deterministic and avoid cascading noise. Test snapshots and editor integration on incomplete code.

## /language-conformance-and-regression

Create a conformance suite from normative semantics and real-world programs. Cover parser, type checker, runtime, standard library, ABI, optimization, cross-platform behavior, and version migration. Use property tests, fuzzing, differential testing, minimized regressions, and performance guardrails. Separate specification failures from implementation bugs and mark unsupported behavior explicitly.
