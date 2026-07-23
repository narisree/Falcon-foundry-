# Onboarding runbooks — precedent corpus index

Completed onboarding runbooks live here and define **house style** — they
override generic documentation. When a new request resembles one of these,
reuse its idioms and note any deltas.

## Status: no tenant-validated runbooks yet — 2 official reference apps available

We haven't completed a client-tenant onboarding yet, so there are no *authored,
tenant-validated* runbooks. But two **official CrowdStrike sample apps** are now
documented as **reference precedents** (strong starting points; not yet validated
by us — verify per engagement). Anatomy lives in
`02-knowledge/foundry-platform/reference-sample-apps.md`.

### Reference precedents (official samples)

- **Custom event stream → LogScale** — `foundry-sample-logscale` ("Custom Data Ingestion to LogScale").
  - Mechanism: Function → FalconPy `FoundryLogScale.ingest_data` (scope `app-logs:write`); lands in `foundry_{app_id}_applicationrepo`.
  - Reuse when: a custom source emits JSON events with no connector.
- **Reference/IOC data → NG-SIEM lookup files** — `foundry-sample-ngsiem-importer` ("Threat Intel Import to NG-SIEM").
  - Mechanism: scheduled workflow → Function downloads feeds → CSV (ECS headers) → FalconPy `NGSIEM().upload_file` (scope `humio-auth-proxy:write`).
  - Reuse when: periodically-refreshed reference/enrichment data (IOC lists, allow-lists).

When we complete a real onboarding, promote an authored runbook here (format
below) and mark it tenant-validated.

## Entry format (when adding one)

```
### <source name> — 08-generated/<folder>/ (promoted <date>)
- Vendor/product/version:
- Format / transport:
- Ingestion method used:
- Parser approach:
- Key idioms worth reusing:
- Gotchas / lessons (refs):
- When to use as precedent:
```

## Promotion

After a runbook is validated in a real tenant and the user confirms it worked,
promote a distilled entry here and update house-style if new conventions emerged.
