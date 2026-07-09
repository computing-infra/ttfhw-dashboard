# Architecture Boundary

## Inbound Interfaces

- dashboard index from data pipeline
- normalized repository report snapshots
- optional static assets

## Outbound Interfaces

- static HTML/JS/CSS deployment
- read-only report UI

## Data Ownership

Authoritative:

- frontend display behavior
- client-side filtering and sorting
- visual components
- static deployment configuration

Not authoritative:

- verification job state
- report normalization rules
- archive retention
- runner execution facts

## Boundary Tests

A change violates this boundary if it:

- creates or mutates verification jobs
- calls runner APIs directly
- rewrites report data as a source of truth
- depends on the old prototype `json/` directory layout
- stores credentials or operator secrets in frontend code

## Boundary Change Rule

Do not silently redefine this boundary in implementation code. If Dashboard
needs to own mutation behavior, backend responsibilities, or new published data
contracts, update `computing-infra/TTFHW` architecture docs or add an ADR before
merging the implementation.
