# Scientific Computing and Numerical Simulation

Engineer simulation software around mathematical correctness, numerical stability, reproducibility, and validation. Establish governing equations, assumptions, units, boundary conditions, and error tolerances before choosing a solver or designing visualizations.

## /scientific-model-formulation
Translate a problem into governing equations, constitutive models, initial/boundary conditions, assumptions, units, and observables. Separate measured inputs, calibrated parameters, and inferred quantities. Record validity ranges and intentionally excluded effects.

## /numerical-method-selection
Compare finite difference, finite volume, finite element, spectral, particle, mesh-free, and reduced-order methods against geometry, conservation, stability, accuracy, and cost. Explain consistency, convergence, stability, and error behavior; do not select a method merely because a library exposes it.

## /ode-pde-solver-engineering
Design ODE/PDE solvers with explicit discretization, timestep policy, adaptive control, tolerances, stiffness handling, nonlinear iteration, and convergence criteria. Define failure states for divergence, singular systems, and non-convergence. Preserve diagnostics and reproducible settings.

## /finite-element-method
Specify weak forms, element families, shape functions, quadrature, degrees of freedom, assembly, boundary constraints, sparse matrix structure, and solver selection. Validate with analytical benchmarks, mesh refinement, patch tests, and dimensional checks. Distinguish numerical convergence from physical-model validity.

## /computational-fluid-dynamics
Design CFD around conservation laws, discretization, turbulence/closure models, compressibility assumptions, boundary conditions, mesh quality, time integration, and physical convergence. Track mass, momentum, and energy balance. Report mesh/model sensitivity; residual reduction alone is not proof of accuracy.

## /multiphysics-coupling
Define coupled fields, interface conditions, coupling direction, strong/weak coupling, synchronization, conservation transfer, and solver orchestration. Handle different time scales, mesh mappings, nonlinear feedback, and failure recovery. Test limiting cases against uncoupled solutions.

## /mesh-generation-and-quality
Specify geometry cleanup, element types, refinement, anisotropy, boundary layers, adaptation, and quality metrics. Preserve physical groups and boundary labels through remeshing. Test degenerate elements, slivers, inverted cells, topology changes, and mesh convergence.

## /scientific-computing-performance
Profile algorithmic complexity, memory traffic, sparse operations, vectorization, parallel scaling, GPU transfer, synchronization, and I/O. Choose CPU, GPU, distributed, or hybrid execution from measured workloads. Report numerical equivalence and scaling efficiency, not just elapsed time.

## /uncertainty-quantification
Model input uncertainty, parameter distributions, measurement error, sensitivity, propagation, and confidence intervals. Select Monte Carlo, sampling, polynomial chaos, Bayesian, or interval approaches based on dimensionality and assumptions. Separate aleatoric and epistemic uncertainty.

## /scientific-data-provenance
Make runs reproducible with immutable input manifests, solver/build versions, parameter files, random seeds, environment metadata, mesh identity, and output checksums. Define restart/checkpoint compatibility, experiment IDs, provenance graphs, and retention. Never overwrite the only source result.

## /scientific-visualization
Design visualization for scalar/vector/tensor fields, time series, slices, streamlines, volume rendering, uncertainty, and comparative runs. Preserve units, coordinate frames, color scales, missing-data semantics, and physical ranges. Avoid misleading interpolation and auto-scaled comparisons that hide differences.

## /simulation-verification-validation
Create a V&V plan separating code verification, solution verification, and physical validation. Use manufactured solutions, analytical benchmarks, conservation checks, mesh/time refinement, sensitivity studies, experimental comparison, and uncertainty budgets. Document limitations and require domain-expert review for consequential engineering claims.

Deliver a model specification, numerical-method rationale, solver settings, verification matrix, reproducibility manifest, performance profile, and uncertainty/limitations report.
