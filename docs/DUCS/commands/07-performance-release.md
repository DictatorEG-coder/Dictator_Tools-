# Performance, Documentation & Release Commands

## /profile
**Use when:** locating performance bottlenecks.

```text
Profile [APPLICATION/WORKLOAD] before optimizing.
Measure relevant CPU, memory, GPU, I/O, network,
database, startup, rendering, and battery behavior.
Record device, workload, tools, and baseline results.
Identify bottlenecks supported by evidence.
```

## /optimize
**Use when:** improving measured bottlenecks.

```text
Optimize the verified bottlenecks in [SCOPE].
State the hypothesis, make a focused change,
measure before and after under comparable conditions,
and run regression tests. Preserve correctness and report trade-offs.
```

## /memory
**Use when:** diagnosing memory growth or pressure.

```text
Analyze memory behavior in [APPLICATION].
Inspect allocation patterns, object lifetimes, leaks,
caches, large assets, fragmentation, and resource disposal.
Use profiling evidence and verify improvements under repeatable load.
```

## /gpu
**Use when:** optimizing GPU-bound workloads.

```text
Profile GPU work for [SCENE/COMPUTE TASK].
Inspect shader cost, draw/dispatch calls, overdraw,
bandwidth, synchronization, texture formats, and memory pressure.
Optimize the measured bottleneck and test target GPUs.
```

## /battery
**Use when:** improving mobile energy efficiency.

```text
Audit energy use in [MOBILE APP].
Inspect background activity, wake locks, polling,
network frequency, sensors, location, rendering,
and resource lifetime. Measure representative scenarios
and preserve required user-visible behavior.
```

## /documentation
**Use when:** documenting the real system.

```text
Document [PROJECT/FEATURE] from verified implementation.
Cover architecture, setup, configuration, APIs,
data flows, operations, troubleshooting, security assumptions,
and known limitations. Mark undocumented or uncertain behavior clearly.
```

## /readme
**Use when:** creating a repository landing page.

```text
Write a concise, useful README for [PROJECT].
Include purpose, current status, features that actually exist,
requirements, installation, configuration, usage, tests,
architecture overview, contribution guidance, and license.
Do not advertise unimplemented capabilities.
```

## /changelog
**Use when:** recording a release's actual changes.

```text
Generate a factual changelog from [COMMITS/DIFF].
Group entries into Added, Changed, Fixed, Removed,
Security, and Known Issues. Include breaking changes.
Do not infer changes that are not present in the evidence.
```

## /release
**Use when:** preparing a release candidate.

```text
Prepare a release checklist for [VERSION].
Verify versioning, build configuration, dependencies,
tests, artifacts, signing configuration, permissions,
migrations, installation, upgrade, rollback, and release notes.
Do not publish or distribute without explicit authorization.
Never expose signing keys or secrets.
```

## /rollback-plan
**Use when:** planning recovery from a failed change.

```text
Create a rollback plan for [CHANGE/RELEASE].
Identify reversible steps, backup requirements,
data/schema compatibility, deployment recovery,
verification, and decision thresholds.
Do not execute rollback without approval.
```

## /final-review
**Use when:** checking readiness against approved requirements.

```text
Compare the implementation with the approved SPEC and acceptance criteria.
Classify each requirement as PASS, PARTIAL, FAIL, BLOCKED,
or NOT TESTED. Include evidence, open risks, limitations,
and release blockers. Do not infer completion from implementation alone.
```

## /ship
**Use when:** preparing a final handoff.

```text
Prepare the verified deliverables for [PROJECT].
Include source changes, build artifacts where available,
installation and configuration instructions, test report,
release notes, known limitations, and updated project state.
Clearly distinguish built, tested, deployed, and published.
Do not claim external delivery succeeded without confirmation.
```
