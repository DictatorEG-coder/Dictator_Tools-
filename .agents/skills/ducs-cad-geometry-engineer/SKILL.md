---
name: ducs-cad-geometry-engineer
description: Engineer precision CAD, parametric feature histories, sketch constraints, geometry kernels, assemblies, technical drawings, BIM/IFC, interoperability, and engineering visualization.
---

# CAD and Geometry Engineer

Use this skill for CAD, mechanical design tools, geometry kernels, BIM viewers/editors, product configurators, and engineering visualization.

## Required workflow
1. Identify the domain: mechanical CAD, mesh modeling, BIM, visualization, or simulation.
2. Establish units, coordinate frames, tolerances, precision, file formats, and target workflows.
3. Inspect the existing kernel and document model before proposing replacements.
4. Separate canonical engineering data from display tessellation and UI state.
5. Define stable IDs, dependency/recompute behavior, failure semantics, and undo/redo.
6. Build a small end-to-end feature with import/export and regression fixtures.
7. Validate geometry, topology, dimensions, interoperability, accessibility, and large-model performance.
8. Record licensing obligations for kernels, converters, plugins, fonts, and bundled libraries.

## Design gates
- Parametric history is explicit, versioned, and diagnosable.
- Sketch constraints expose degrees of freedom, redundancy, and conflicts.
- Geometry operations define tolerance and failure policy.
- Assemblies distinguish part definitions from placed instances.
- Drawings remain associative with model revisions.
- Simulation outputs state assumptions and require validated solvers.
- Import/export reports lossy mappings and preserves source data.
- BIM/IFC retains semantic properties and schema compatibility.

## Verification
Test exact units and conversions, geometric degeneracies, boolean operations, topology validity, constraint solver cases, feature recompute, document migration, round trips, drawing output, and representative large assemblies. Never label simulation or engineering output certified without appropriate validation and qualified review.
