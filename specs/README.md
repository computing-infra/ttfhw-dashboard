# Dashboard Specs

The dashboard is a read-only frontend over published TTFHW report snapshots.

## Scope

Primary capabilities:

- load dashboard index
- render summary statistics
- render repository detail reports
- filter and sort reports
- visualize status and duration
- support static deployment

## Non-Goals

- triggering verification runs
- mutating queue state
- normalizing raw runner outputs
- storing report history
- calling runner services directly

## Expected Future Specs

- `data-client.md`
- `routing.md`
- `visual-regression.md`
- `deployment.md`

## Required Workflow Specs

- `workflows/ai-development-workflow.md`
- `foundations/quality-gates.md`
- `governance/source-of-truth.md`
