# AI Agent Instructions

This repository owns the read-only TTFHW dashboard.

Architecture authority: https://github.com/computing-infra/TTFHW

## Read First

Before editing, read:

1. `specs/README.md`
2. `specs/architecture-boundary.md`
3. `specs/workflows/ai-development-workflow.md`
4. `specs/foundations/quality-gates.md`
5. `specs/governance/source-of-truth.md`
6. `../TTFHW/docs/architecture/data-contract.md` when available locally
7. `../TTFHW/docs/architecture/implementation-consistency.md` before changing architecture assumptions

## Ownership

Owns:

- summary views
- repository detail views
- filtering, sorting, charts, and navigation
- typed dashboard data client
- static frontend deployment

Does not own:

- job scheduling
- runner execution
- queue mutation
- report normalization
- long-term archive authority

## AI Delivery Rules

- Treat dashboard data as read-only.
- Read dashboard indexes through typed adapters.
- Do not add backend task mutation APIs.
- Do not import control-plane or runner internals.
- Validate generated pages with screenshots once UI exists.
- Keep UI decisions aligned with data contracts, not legacy file layouts.
- If implementation changes platform architecture, repository boundaries,
  contracts, static deployment, dashboard data semantics, or security
  assumptions, update `computing-infra/TTFHW` architecture docs or ADRs in the
  same change set or a linked prerequisite.

## Local Checks

```bash
pre-commit run --all-files
```

When app code exists, add lint, typecheck, build, and Playwright smoke checks.

## Evidence

Use `../TTFHW/docs/ai-templates/pr-self-check.md` for author self-checks and
`../TTFHW/docs/ai-templates/review-report.md` for independent review reports
when available locally.
