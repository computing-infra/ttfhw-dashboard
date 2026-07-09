# Quality Gates

## Always Required

```bash
pre-commit run --all-files
```

## Required Once Code Exists

- lint
- typecheck
- production build
- data fixture render tests
- Playwright smoke tests for key pages
- `NEXT_PUBLIC_*` secret exposure checks
- architecture consistency check for read-only behavior, data contracts, and static deployment changes
- secret, private-key, sensitive-path, actionlint, and YAML lint checks

## Blockers

- dashboard mutates verification jobs or queues
- UI depends on prototype `json/` directory layout
- unknown or missing data is hidden as success
- static deployment is broken
- frontend exposes secrets or internal credentials
- data adapter bypasses published contracts
- `NEXT_PUBLIC_*` variables expose token, password, secret, API key, or private key values
- implementation changes architecture assumptions without updating `TTFHW` docs or ADRs
