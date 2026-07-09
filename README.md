# TTFHW Dashboard

Standalone frontend for TTFHW verification reports.

## Responsibility

This repository owns presentation only:

- summary and detail views for verification results
- filtering, sorting, charts, and operator-friendly navigation
- static deployment artifacts
- data adapters for versioned report indexes

It must not run verification jobs, mutate queues, or store authoritative verification history.

## Recommended Stack

- Next.js with TypeScript for static or hybrid deployment
- A typed client generated or validated from the data-pipeline schemas
- TanStack Query or simple static data loaders depending on deployment mode
- Recharts, ECharts, or a similar charting package for report visualizations
- Storybook or component previews once UI complexity grows

## Boundary

Inputs: immutable dashboard index and report snapshots from `ttfhw-data-pipeline`.

Outputs: static site or frontend application deployment.
