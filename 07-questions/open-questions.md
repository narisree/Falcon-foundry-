# Open questions — tracked across sessions

Skimmed at session start. Resolve via research or by asking the user; when
resolved, move the answer into the relevant knowledge file and note it here.

## Platform-level (resolve per engagement / via official docs)

- **Q1 — Current CPS version & required-field list.** The CrowdStrike Parsing
  Standard maps to ECS with deviations; exact current version and required
  fields need confirmation against live CPS docs (bootstrap fetch was 403).
  *(status: open — verify at first real runbook.)*
- **Q2 — Exact console navigation** for adding a data connector and parser in
  the client's Falcon release. UI drifts between versions. *(status: open —
  verify in-tenant per engagement.)*
- **Q3 — Supported ingestion methods** and their current names (HEC/HTTP push,
  Falcon LogScale Collector, CrowdStream/Cribl, API poll, S3). Which apply
  depends on the specific source. *(status: open — resolve per source.)*

## Per-request (the agent will ask when a request arrives)

- Log source name / vendor / product / version.
- Log format + a sanitized sample.
- Transport / how it emits.
- Volume / EPS if relevant.
- Target data model / use case (detection vs. compliance vs. search-only).
- Environment constraints (collector host availability, egress).

## Resolved

- (none yet)
