---
name: dashboard-development
description: Use when implementing or reviewing TTFHW dashboard changes involving read-only report views, data clients, static deployment, charts, tables, routing, visual QA, or frontend contract consumption.
---

# Dashboard Development

## Workflow

1. Read `AGENTS.md` and `specs/architecture-boundary.md`.
2. Read `specs/workflows/ai-development-workflow.md` and `specs/foundations/quality-gates.md`.
3. Confirm input data against the dashboard index/report contract.
4. Keep data access behind typed adapters.
5. Build UI around real report states: success, failed, partial_success, not_run, skipped, unknown.
6. Run lint/type/build checks when app code exists.
7. Use Playwright screenshots for UI changes once pages exist.
8. Run `pre-commit run --all-files`.

## Design Rules

- Dashboard is read-only.
- Prefer static deployment by default.
- Do not use legacy local `json/` paths as a platform API.
- Keep charts inspectable and accessible.
- Avoid hiding missing or unknown data.

## Review Checklist

- Does this change depend only on published dashboard data?
- Does it preserve static deployment?
- Are loading, empty, and error states defined?
- Are mobile and desktop layouts considered?
