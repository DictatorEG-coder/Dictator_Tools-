# Geospatial, Mapping, and Location Engineering

Inspect target hardware, protocols, providers, data formats, and constraints before implementation. Use standards and maintained platform APIs; record exact versions and licensing boundaries.

## /geospatial-system-architecture

**Goal:** Geospatial system architecture.

Coordinate reference systems, data sources, tile pipelines, and client/server responsibilities.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /coordinate-reference-and-projection-engineering

**Goal:** Coordinate reference and projection engineering.

CRS selection, transformations, datum, units, precision, and axis-order correctness.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /vector-and-raster-tile-pipelines

**Goal:** Vector and raster tile pipelines.

Tile schemas, zoom levels, generalization, caching, style layers, and update strategy.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /map-rendering-and-camera-interaction

**Goal:** Map rendering and camera interaction.

GPU rendering, camera controls, gestures, pitch/bearing, animation, and accessibility.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /geocoding-and-reverse-geocoding

**Goal:** Geocoding and reverse geocoding.

Address normalization, confidence, locale, ambiguity, and provider constraints.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /routing-and-network-analysis

**Goal:** Routing and network analysis.

Graph models, turn restrictions, weights, snapping, route alternatives, and ETA uncertainty.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /spatial-indexing-and-query-engineering

**Goal:** Spatial indexing and query engineering.

R-trees, geohashes, H3/S2 concepts, spatial joins, and query plans.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /location-permission-and-privacy

**Goal:** Location permission and privacy.

Purpose limitation, foreground/background permission, precision controls, and retention.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /gps-sensor-fusion-and-tracking

**Goal:** GPS, sensor fusion, and tracking.

Noisy fixes, inertial sensors, map matching, smoothing, and confidence estimates.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /offline-maps-and-region-downloads

**Goal:** Offline maps and region downloads.

Packaged regions, versioning, storage budgets, update, and cache invalidation.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /geospatial-data-import-and-validation

**Goal:** Geospatial data import and validation.

GeoJSON, vector formats, topology, geometry validity, and attribute preservation.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /map-accessibility-and-localization

**Goal:** Map accessibility and localization.

Non-map alternatives, accessible markers, keyboard navigation, RTL labels, and locale-aware units.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /geospatial-performance-and-cost

**Goal:** Geospatial performance and cost.

Tile request budgets, overdraw, caching, data egress, and device performance.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## Shared quality gates

- Preserve data integrity and user control across failure, migration, and recovery.
- Apply least privilege, secure defaults, and privacy minimization.
- Test realistic devices, networks, formats, and lifecycle events—not only happy paths.
- Keep provider terms, data licenses, and runtime dependencies explicit.
- Require approval for destructive, production, or externally visible operations.
