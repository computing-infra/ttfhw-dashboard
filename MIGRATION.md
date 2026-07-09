# Dashboard Migration

This repository migrates prototype dashboard behavior into an independent
read-only TTFHW dashboard.

Architecture authority: `computing-infra/TTFHW`.

## Source Areas

Prototype source repository: `kerer-ai/ttfhw-verify-batch`.

Relevant areas:

- `app/`
- `components/`
- `lib/`
- `static/`
- `package.json`
- `next.config.js`
- generated `docs/` output for visual reference only

## Target Responsibilities

The dashboard owns:

- summary views
- repository detail views
- filtering, sorting, charting, and navigation
- typed data adapters for dashboard indexes
- static frontend deployment
- visual and build validation

It does not own:

- verification execution
- job scheduling
- queue mutation
- report normalization
- long-term archive authority
- secrets or operator credentials

## Rewrite Strategy

Do not couple the new dashboard to prototype `json/` paths. Build around the
published `DashboardIndex` and per-repository report contracts emitted by
`ttfhw-data-pipeline`.

Migration approach:

1. Recover useful UI flows from prototype pages.
2. Define typed data adapters for `DashboardIndex` and `RunReport`.
3. Build static-friendly summary and detail pages.
4. Cover loading, empty, error, unknown, success, failed, partial, skipped, and
   not-run states.
5. Add visual smoke tests once UI exists.

## Prototype Behavior To Preserve

- repository list and summary metrics
- repository detail report reading experience
- filtering and status comparison
- static deployment expectations
- useful visual grouping from existing pages

## Prototype Behavior To Drop

- dashboard mutation of jobs or queues
- direct dependency on prototype `json/` directory layout
- backend task controls in frontend source
- implicit success when data is missing or unknown
- frontend exposure of secrets through public environment variables

## Contract Dependencies

Reads:

- `DashboardIndex`
- per-repository `RunReport`
- optional static assets

Writes:

- static frontend assets only

The dashboard must reject unknown major schema versions by default.

## Migration Milestones

### M1: Frontend Skeleton

- scaffold app framework
- add typed data client interfaces
- add fixture-backed rendering path

Exit criteria:

- app can build against local fixture data

### M2: Summary View

- render dashboard summary metrics
- add repository table or list
- support filtering and sorting

Exit criteria:

- summary view works without control-plane or runner access

### M3: Detail View

- render per-repository report details
- show status vocabulary consistently
- handle partial, skipped, unknown, and failed states honestly

Exit criteria:

- detail view renders representative fixtures

### M4: Static Deployment And Smoke Tests

- configure static deployment target
- add lint, typecheck, build, and smoke tests
- add screenshot validation for key pages

Exit criteria:

- production build passes
- dashboard remains read-only

## Acceptance Criteria

- dashboard renders from data-pipeline output only
- dashboard has no runner or control-plane internals
- static deployment remains supported
- architecture docs and implementation are synchronized
