# Build Systems, Package Management, and Toolchains

Use these prompts to make builds repeatable, secure, portable, and efficient. A green build is not proof of a reproducible or trustworthy artifact.

## /build-system-architecture

Design a build graph with explicit inputs, outputs, actions, toolchains, environment, and dependency edges. Choose Make, Ninja, Bazel, Meson, CMake, Gradle, or another system based on project constraints rather than fashion. Define incremental correctness, parallelism, hermeticity, developer ergonomics, and CI parity. Document migration cost and escape hatches.

## /dependency-resolution-and-lockfiles

Design dependency resolution with semantic version constraints, lockfiles, transitive graph visibility, platform markers, optional features, conflict handling, and deterministic upgrades. Define registry trust and namespace ownership. Make lockfile updates reviewable and reproducible. Avoid floating versions in release builds and document exceptions for security updates.

## /hermetic-and-reproducible-builds

Make builds depend only on declared inputs. Pin compilers, SDKs, environment variables, locale, timestamps, network access, and generated files. Compare independent build outputs and explain nondeterminism. Use isolated workers and controlled caches. Do not claim reproducibility until independent clean builds produce matching outputs or documented normalized equivalence.

## /incremental-build-cache

Design local and remote caches with content-addressed keys, toolchain identity, action inputs, cache invalidation, concurrency, eviction, and access control. Prevent cache poisoning and cross-tenant leakage. Measure hit rate and end-to-end build time. Ensure cache misses remain correct and remote caches are optional for local development.

## /cross-compilation-toolchain

Engineer cross-compilation for target triples, sysroots, SDK versions, ABI, linker, C library, code signing, and emulation. Separate host tools from target artifacts. Validate generated binaries on the actual target or a faithful emulator. Record unsupported architectures and avoid mixing incompatible headers or libraries.

## /package-manager-and-registry

Design package publication, metadata, dependency graph, version immutability, checksums, signatures, mirrors, yanking/deprecation, and vulnerability response. Protect namespace ownership and publishing credentials. Define package provenance and retention. Test installation from a clean environment and document how consumers verify authenticity.

## /sbom-and-artifact-provenance

Generate and retain SBOMs and provenance for release artifacts. Record source revision, builder identity, dependencies, build recipe, toolchain, and attestations. Choose SPDX or CycloneDX according to consumers. Verify signatures and provenance in CI. Do not treat an SBOM as proof that dependencies are safe or complete.

## /compiler-toolchain-bootstrap

Design bootstrapping for compilers and foundational tools. Document stage0 trust, seed binaries, self-hosting stages, cross-builds, deterministic outputs, and recovery if a stage fails. Verify bootstrap outputs and keep bootstrap dependencies pinned. Do not silently trust downloaded toolchains or binary caches.

## /ci-build-matrix-and-artifact-promotion

Create CI matrices for OS, architecture, compiler, runtime, feature flags, and build modes. Separate validation artifacts from release candidates. Promote immutable artifacts between stages rather than rebuilding silently. Define required checks, flaky-test policy, retention, provenance, and rollback. Do not weaken gates to make a pipeline green.

## /release-signing-and-update-integrity

Design release signing and update verification using protected keys, key rotation policy, threshold or offline signing where appropriate, metadata expiry, rollback prevention, and recovery. Keep private keys outside source control and ordinary CI logs. Any change to real signing keys, production trust roots, or update channels requires explicit owner approval.

## /supply-chain-policy-and-dependency-governance

Create policies for dependency intake, license review, maintainer health, vulnerability response, typosquatting, build scripts, transitive dependencies, and vendored code. Pin and verify sources; minimize dependencies. Define exception ownership and expiry. Treat package metadata and install scripts as untrusted.

## /build-performance-and-diagnostics

Profile configure, dependency resolution, compilation, linking, packaging, and tests separately. Use build traces, critical-path analysis, parallelism, remote execution, and cache telemetry. Preserve diagnostic quality and reproducibility while optimizing. Report baseline, machine, toolchain, cache state, and measured improvement.
