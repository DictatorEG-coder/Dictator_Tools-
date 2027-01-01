---
name: ducs-scientific-simulation-engineer
description: Engineer scientific computing and numerical simulation workflows including FEM, CFD, multiphysics, meshing, uncertainty quantification, reproducibility, visualization, and verification/validation.
---

# Scientific Simulation Engineer

Use this skill for numerical computing, engineering solvers, scientific visualization, and simulation platforms.

## Required workflow
1. Establish the physical/mathematical model, units, assumptions, boundary conditions, and validity range.
2. Inspect the existing solver, data model, numerical libraries, and target hardware.
3. Select a method based on stability, conservation, convergence, geometry, and cost.
4. Define numerical tolerances and failure diagnostics before implementation.
5. Separate model inputs, solver state, output data, and visualization.
6. Implement a benchmarkable vertical slice with reproducible inputs.
7. Verify against analytical/manufactured solutions, conservation laws, refinement studies, and experiments where available.
8. Profile real workloads and document limitations and uncertainty.

## Design gates
- Units and coordinate conventions are explicit and checked.
- Mesh quality and boundary labels survive geometry changes.
- Solver convergence is not confused with physical correctness.
- Coupled solvers define synchronization and conservation transfer.
- GPU/parallel execution has a numerical-equivalence strategy.
- Runs record solver versions, parameters, seeds, mesh identity, and checksums.
- Visualizations preserve units, scales, and missing-data semantics.
- Engineering claims state verification, validation, and uncertainty limits.

## Verification
Maintain benchmark fixtures, mesh/time refinement tests, conservation checks, manufactured solutions, sensitivity analysis, and reproducibility manifests. Report numerical failures and unrun tests honestly. Never certify safety-critical results or claim physical validity from a visually plausible plot.
