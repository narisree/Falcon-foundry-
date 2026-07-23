# 2026-07-23 — Cloned & dissected two official Foundry sample apps

## What we did
Cloned `CrowdStrike/foundry-sample-logscale` and `foundry-sample-ngsiem-importer`
(public, `--depth 1`) and read their real manifests, function code, schemas, and
the scheduled workflow. Extracted anatomy into the knowledge base as **reference
precedents** (official samples; not yet tenant-validated by us).

## Key finding — two distinct ingestion mechanisms
1. **Event ingest** (foundry-sample-logscale): Function → FalconPy `FoundryLogScale.ingest_data(BytesIO)` / `APIHarnessV2 IngestDataV1`; scope `app-logs:write`; lands in `foundry_{app_id}_applicationrepo`. Caller field is `payload` (per its request_schema) — corrected my earlier `data` note.
2. **Lookup-file upload** (foundry-sample-ngsiem-importer): scheduled workflow → Function downloads OSINT feeds → CSV with **ECS-named headers** → FalconPy `NGSIEM().upload_file(lookup_file=, repository="search-all")`; scope `humio-auth-proxy:write`.

## Knowledge added / changed
- **New** `reference-sample-apps.md` — full anatomy of both apps (manifests, function code, schemas, scheduled workflow, comparison table).
- **New source** `03-research/sources/2026-07-23-foundry-sample-apps.md`.
- Registered both as **reference precedents** in `onboarding-runbooks/_index.md` (corpus no longer "empty" — has 2 official reference apps).
- Corrected the `payload` note in `logscale-ingest-via-functions.md`; updated indexes.

## Lessons captured
L-2026-07-23-014 (two ingestion mechanisms by data type), -015 (normalize to ECS at emit — CSV headers), -016 (scheduled poll = Schedule-trigger workflow → function). Added a **second pattern-library entry** (scheduled reference/IOC → lookup files) and linked the first to the logscale precedent.

## State for next session
The agent now has two authentic, end-to-end reference precedents covering both
event-stream and reference-data ingestion. Next real onboarding request can lean
on these directly; completing one in a client tenant would promote the first
authored, tenant-validated runbook into the corpus.
