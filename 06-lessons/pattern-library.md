# Pattern library — source-shape → idiomatic onboarding approach

Append after every successful runbook. Lets future requests reuse a proven
approach. Format in `.claude/rules/self-improvement.md`. Newest at top.

## Patterns

### Custom/proprietary source, no NG-SIEM connector, JSON-able events → Foundry Function → LogScale

**Example input:** "Onboard our in-house app's alerts / a niche vendor's REST API — no connector exists."
**Idiomatic approach:**
- **Ingestion:**
  - Push/webhook source → Foundry Function with a `@FUNC.handler(method="POST", path="/webhook")` that transforms and ingests.
  - API/pull source → Foundry **workflow** on a schedule → Function polls the API (paginate within the 15-min/256MB–1GB function limits) → ingests.
  - Simple REST fetch with no custom transform/UI → consider Fusion SOAR **HTTP Action** instead of a full app.
- **Write path:** FalconPy `FoundryLogScale.ingest_data(data_file=BytesIO(dumps(data).encode("utf-8")))` (Service Class, recommended) or `APIHarnessV2.command("IngestDataV1", files=...)`. Scopes `app-logs:read`/`app-logs:write` in `manifest.yml`; context auth when deployed.
- **State:** checkpoint last-processed timestamp in a **Collection** (`CustomStorage` Put/Search/Get) for incremental, non-duplicating pulls.
- **Normalization:** map fields to CPS/ECS (see `normalization-mappings/`); handle timestamp format/TZ explicitly.
- **Validation:** NG-SIEM **Advanced event search** over `#repo=foundry_{app_id}_applicationrepo` (1-2 min index delay); confirm expected fields; optionally `join` with Falcon telemetry.
**When to use:** custom source not in the connector catalog that can emit/expose JSON events and where a Foundry app is acceptable infrastructure.
**Source runbook:** reference precedent `02-knowledge/foundry-platform/reference-sample-apps.md` (foundry-sample-logscale)
**Lesson refs:** L-2026-07-23-007, -008, -009, -010, -011, -014

### Periodically-refreshed reference/IOC data → NG-SIEM lookup files (scheduled)

**Example input:** "Pull these OSINT threat-intel feeds (or a vendor IOC API) into NG-SIEM daily for enrichment/matching."
**Idiomatic approach:**
- **Ingestion:** a Foundry **workflow** with a `Schedule` trigger (cron `time_cycle`, `tz`, `provision_on_install: true`) invokes a Python function action (`functions.<fn>.<handler>`).
- **Function:** downloads each feed (`requests.get(timeout=...)`), parses/validates (e.g. `ipaddress` for IPv4, skip `#` comments), writes a **CSV with ECS-named headers** (`destination.ip`, `file.hash.sha1`, `dns.domain.name`, `url.original`), then `NGSIEM().upload_file(lookup_file=csv, repository="search-all")`. Scope: `humio-auth-proxy:write`.
- **Normalization:** ECS/CPS field names ARE the CSV headers (normalize at emit).
- **Validation:** confirm the lookup file exists in the target repo; use it in a `match()`/lookup query against telemetry.
**When to use:** reference/enrichment lists that refresh on a cadence — NOT high-volume event streams (use the LogScale-ingest pattern for those).
**Source runbook:** reference precedent `02-knowledge/foundry-platform/reference-sample-apps.md` (foundry-sample-ngsiem-importer)
**Lesson refs:** L-2026-07-23-014, -015, -016

---

Seed template:

```
### <source-shape signature, e.g. "syslog-over-TCP appliance, key=value payload">

**Example input:** <one line>
**Idiomatic approach:**
- ingestion method + why
- parser/normalization approach
- validation approach
**When to use:** <one sentence>
**Source runbook:** 08-generated/<folder>/
**Lesson refs:** L-XXXX-XX-XX-NNN, ...
```
