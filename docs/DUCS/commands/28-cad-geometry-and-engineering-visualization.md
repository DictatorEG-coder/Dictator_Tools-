# CAD, Geometry, and Engineering Visualization

Treat CAD as precision engineering software, not a decorative 3D editor. Establish units, tolerances, coordinate systems, topology guarantees, document history, and exchange requirements before designing the viewport. Separate exact engineering geometry from tessellated display meshes.

## /parametric-cad-architecture
Design a feature-based document model with stable object identity, dependency graph, recompute order, parameters, expressions, references, and explicit failure states. Define editability, feature suppression, rollback, version migration, and recovery. Prevent fragile references where topology changes; provide understandable dependency diagnostics.

## /sketch-constraint-solver
Specify 2D sketch entities, geometric constraints, dimensional constraints, degrees of freedom, solver status, redundancy, conflict detection, and under/fully-constrained states. Define units and precision, solver tolerances, incremental solving, drag behavior, and deterministic test fixtures. Never silently alter dimensions to make an invalid sketch appear solved.

## /geometry-kernel-brep
Choose exact B-rep, NURBS, polygon meshes, implicit fields, CSG, or hybrid representations according to required operations and exchange formats. Define topology validity, tolerances, boolean robustness, tessellation quality, healing, and failure reporting. Keep kernel operations isolated behind adapters and test degenerate geometry.

## /cad-assembly-model
Model assemblies with component instances, transforms, constraints/joints, references, suppression, configurations, and bill-of-materials identity. Distinguish source part documents from placed instances. Define mate solving, cyclic constraints, broken references, lightweight loading, and nested assembly performance.

## /technical-drawing-dimensioning
Generate drawing views from model geometry with projection standards, sections, detail views, hidden lines, annotations, dimensions, tolerances, title blocks, and scale. Preserve associativity so model changes update drawings predictably. Validate dimension placement, unit formatting, line weights, font embedding, and print/export fidelity.

## /engineering-simulation-workbench
Define simulation workflows such as FEA, CFD, thermal, kinematic, or structural analysis without implying that a UI creates validated engineering results. Specify material properties, boundary conditions, mesh generation, solver configuration, convergence, units, provenance, and result interpretation. Require benchmark cases and qualified review for safety-critical decisions.

## /cad-interoperability
Create import/export contracts for STEP, IGES, STL, OBJ, glTF, DXF, and domain formats such as IFC where relevant. Map units, axes, colors, names, assemblies, metadata, and tolerances explicitly. Report unsupported features and lossy conversions; test round trips and preserve source files.

## /precision-viewport-interaction
Design camera navigation, selection filters, snapping, coordinate entry, measurement, sectioning, gizmos, workplanes, and precise picking. Support keyboard alternatives, numeric input, undoable transforms, high-DPI behavior, and clear selection feedback. Distinguish screen-space convenience from model-space precision.

## /large-model-performance
Plan progressive loading, visibility culling, level of detail, instancing, spatial indexes, cached tessellation, background recompute, cancellation, and memory release. Keep exact geometry available for critical operations while rendering simplified representations. Benchmark large assemblies and avoid blocking the UI thread.

## /bim-ifc-engineering
Model IFC entities, spatial hierarchy, property sets, relationships, classifications, units, georeferencing, and schema versions. Preserve semantic data during geometry conversion and validate against target IFC schemas and IDS requirements. Distinguish BIM authoring from merely displaying a mesh.

## /cad-validation-tolerances
Define geometric invariants, precision policy, kernel tolerance, dimensional tolerance, validation levels, and acceptable repair operations. Test zero-length edges, self-intersections, non-manifold meshes, sliver faces, tiny features, unit conversion, and large coordinate values. Record repairs and never silently discard engineering intent.

## /product-configurator-3d
Design a configurable product model with constrained options, compatibility rules, pricing inputs, saved configurations, and reproducible scene state. Separate business rules from visual presentation. Provide camera controls, material/finish previews, part visibility, variant comparison, accessibility, and export of both visual assets and structured configuration data.

Deliver a document schema, geometry representation decision, units/tolerance policy, interaction specification, exchange matrix, validation suite, and performance targets.
