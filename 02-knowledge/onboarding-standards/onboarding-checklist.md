# Onboarding checklist — the canonical spine of every runbook

Every onboarding runbook is checked against this spine. A runbook that skips a
section without justification is incomplete. This is the "standard" the quality
gates measure against; it is process, not a set of unverified product claims.

## A. Scoping (before touching the console)

- [ ] Source identified: vendor, product, version.
- [ ] Log format known and a **representative, sanitized sample** obtained.
- [ ] Transport known: how the source emits (syslog UDP/TCP, file, API/webhook, S3, Windows Event Log, etc.).
- [ ] Volume / EPS estimated if it affects ingestion choice.
- [ ] Use case defined: detection, compliance, or search-only — this affects how far normalization must go.
- [ ] Target data model / expected normalized fields identified.

## B. Prerequisites & permissions

- [ ] Required Falcon roles / RBAC identified and sourced.
- [ ] Required API scopes (if API-based) identified and sourced.
- [ ] Collector/connector host requirements (OS, network egress, ports) identified.
- [ ] Firewall / network path from source → collector → Falcon cloud confirmed.

## C. Ingestion method (choose and justify)

- [ ] Method chosen from the real options (Falcon LogScale Collector, existing connector variant, HTTP/HEC-style push, API poll, syslog, S3, etc.).
- [ ] Choice justified against at least one alternative, with a source.
- [ ] Any intermediate infrastructure (collector host, forwarder) specified.

## D. Parsing & normalization

- [ ] Parser approach chosen (custom parser, adapt an existing one, built-in).
- [ ] Field extraction defined against the actual sample.
- [ ] Normalization mapping to the data model, with transforms for scale/unit/type/timestamp (see `../normalization-mappings/`).
- [ ] Timestamp handling: format, timezone, precision addressed explicitly.

## E. Validation

- [ ] How to confirm events are **arriving** (search/query over the new source).
- [ ] How to confirm events are **parsing** (expected fields populated, no parse errors).
- [ ] How to confirm normalization (data-model fields correct).
- [ ] At least one concrete test query with expected result.

## F. Sourcing (the cardinal gate)

- [ ] Every concrete claim carries a citation or an explicit "inference" flag.
- [ ] All cited URLs were actually retrieved (recorded in `03-research/sources/`).
- [ ] Gaps where no authentic source was found are listed, not hidden.

## G. Handover

- [ ] Confidence breakdown included (per element, MIN overall).
- [ ] "What to lab-test first" list included.
