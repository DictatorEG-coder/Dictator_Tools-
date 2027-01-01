# Operating Systems and Runtime Engineering

Use these prompts for kernels, operating systems, system services, runtimes, drivers, and low-level platform work. Hardware and boot changes are high risk: use emulators or isolated test devices first, preserve recovery paths, and never bypass security controls.

## /os-architecture

Act as a principal operating-systems architect. Define kernel/user-space boundaries, system-call ABI, process model, memory model, IPC, drivers, filesystem, security model, boot chain, service management, package management, and compatibility goals. Compare monolithic, microkernel, and hybrid approaches against actual requirements. Deliver threat model, subsystem map, boot/recovery strategy, and staged milestones.

## /kernel-subsystem-engineering

Design or audit a kernel subsystem with explicit invariants, synchronization, ownership, interrupt context constraints, error handling, and resource limits. Separate privileged code from policy where possible. Document lock ordering, lifetime rules, failure modes, and observability. Use unit tests, model checks, emulator tests, and hardware tests only when safe and authorized.

## /process-thread-scheduling

Engineer process and thread lifecycle, scheduler classes, priorities, preemption, affinity, timers, context switching, signals, and starvation controls. Define fairness and latency objectives. Analyze priority inversion, deadlocks, CPU topology, and real-time constraints. Benchmark under mixed workloads and report scheduler assumptions rather than claiming deterministic latency without evidence.

## /virtual-memory-and-memory-safety

Design virtual address spaces, page tables, allocation, mapping, copy-on-write, swapping, memory-mapped files, guard pages, and protection domains. Define OOM policy and fragmentation behavior. Review integer overflow, use-after-free, race, DMA, and speculative-execution assumptions. Use sanitizers, fuzzing, fault injection, and architecture-specific validation.

## /filesystem-and-storage-engine

Design filesystem semantics for names, permissions, links, atomic rename, durability, journaling or copy-on-write, crash recovery, quotas, encryption, and removable media. Define consistency and fsync guarantees. Test power-loss and corruption scenarios in disposable images; never test destructive recovery on user data. Include format migration and backup strategy.

## /drivers-and-hardware-abstraction

Engineer a driver with device discovery, bus enumeration, register access, DMA, interrupts, power management, hotplug, firmware interaction, and teardown. Validate hardware documentation and supported revisions. Define isolation and failure recovery. Keep device-specific behavior behind stable interfaces and never write arbitrary hardware registers without a verified specification.

## /syscalls-abi-and-ipc

Specify system calls, calling conventions, error codes, structure layout, versioning, IPC primitives, shared memory, handles, and capability transfer. Preserve ABI compatibility deliberately. Validate boundary checks, TOCTOU behavior, integer widths, alignment, and permission inheritance. Add compatibility tests across user-space versions.

## /boot-chain-and-firmware-interface

Design a secure boot path from firmware through bootloader, kernel, initramfs, root filesystem, and service startup. Define trust anchors, measured/verified boot expectations, rollback protection, recovery mode, update atomicity, and failure diagnostics. Never alter production signing keys or firmware without explicit authorization and a tested recovery route.

## /service-manager-and-system-daemons

Design service supervision, dependency ordering, readiness, restart policy, resource limits, logs, timers, sockets, user sessions, and shutdown. Prevent restart loops and dependency deadlocks. Separate service identity and privileges. Test boot storms, partial startup, crashes, upgrades, and clean shutdown.

## /sandboxing-and-capability-security

Design isolation using namespaces, capabilities, syscall filtering, mandatory access control, filesystem/network restrictions, and resource quotas appropriate to the OS. State threat assumptions and known escape classes. Use least privilege and defense in depth; do not describe a container as a complete security boundary without evaluating its host kernel and configuration.

## /os-observability-and-diagnostics

Build low-overhead tracing, counters, crash dumps, structured logs, boot timelines, memory pressure signals, and diagnostic bundles. Protect user data and secrets in dumps. Define ring-buffer limits, sampling, symbolication, and retention. Verify instrumentation overhead and recovery behavior under disk-full and low-memory conditions.

## /os-compatibility-and-platform-testing

Create a matrix for CPU architectures, firmware, devices, filesystems, drivers, user-space ABI, virtualization, suspend/resume, power management, and upgrades. Test boot, install, rollback, recovery, peripherals, and security updates in emulators and representative hardware. Clearly separate emulator coverage from hardware validation.

## /runtime-and-standard-library-engineering

Design a language runtime and standard library around startup, memory management, threads, async I/O, exceptions, FFI, locale, filesystem, networking, and versioning. Define compatibility and resource limits. Benchmark startup and throughput on target hardware. Treat native extensions and FFI boundaries as privileged code and test them accordingly.
