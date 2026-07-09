# AI Development Workflow

Follow the platform workflow in `computing-infra/TTFHW/spec/workflows/ai-development-workflow.md`.

This repository adds dashboard-specific gates.

## Required Sequence

```text
intake
-> read-only boundary check
-> data contract check
-> UI state plan
-> implementation
-> visual/build validation
-> self-check
-> independent review
```

## Read-Only Boundary Check

Before editing, confirm:

- dashboard does not mutate jobs or queues
- data comes from published dashboard index/report contracts
- no control-plane or runner internals are imported
- static deployment remains possible
- architecture impact, including whether `TTFHW` docs or ADRs must be updated

If implementation requires changing dashboard ownership, data contracts, static
deployment assumptions, or read-only behavior, stop broad implementation work
and update `computing-infra/TTFHW` architecture docs or ADRs before continuing.

## UI State Plan

Any UI change should cover:

- loading
- empty
- error
- unknown data
- success
- failed
- partial_success
- not_run or skipped

## Validation Evidence

Until code exists, provide spec-only evidence. Once app code exists:

```bash
pre-commit run --all-files
npm run lint
npm run typecheck
npm run build
```

Future gates:

- Playwright smoke screenshots
- responsive layout checks
- data fixture rendering tests

## Architecture Consistency

Implementation and architecture must agree before review. Changes to read-only
behavior, published dashboard contracts, static deployment, data source model, or
security assumptions require a synchronized `TTFHW` architecture document or ADR.
