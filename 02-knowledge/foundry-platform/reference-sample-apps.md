# Reference sample apps — two real custom-ingestion Foundry apps

Anatomy of two **official CrowdStrike sample apps** (cloned & read 2026-07-23),
both directly on this agent's mission: getting custom data into NG-SIEM without a
catalog connector. They are authentic reference implementations — not yet
validated in a client tenant by us, so treat as strong precedent, verify per
engagement. Together they show **two distinct ingestion mechanisms**.

---

## A. `foundry-sample-logscale` — "Custom Data Ingestion to LogScale"

**Mechanism:** a Python function writes **event data** into the app's own Falcon
LogScale repository. **Use for:** streaming custom/proprietary events (alerts,
security events) for search & correlation.

### manifest.yml (key parts, authentic)
```yaml
name: Custom Data Ingestion to LogScale
manifest_version: "2023-05-09"
ui:
  homepage: pages.data-ingestion          # a submit form
  pages: { data-ingestion: { path: ui/pages/data-ingestion/src, ... } }
auth:
  scopes:
    - app-logs:read       # query
    - app-logs:write      # ingest
functions:
  - name: ingest
    config: { use_uber_class: false }     # toggle Service vs Uber class
    path: functions/ingest
    handlers:
      - name: LogScale Ingest
        method: POST
        api_path: /ingest
        request_schema: request_schema.json
        response_schema: response_schema.json
        workflow_integration: { disruptive: false, system_action: false, tags: [LogScale] }
    language: python
```
Note manifest facts: handler key is **`api_path`** (not "path"); handlers reference
**`request_schema`/`response_schema`** JSON files; `workflow_integration` exposes
the handler to Fusion SOAR; UI page CSP allow-lists `cdn.jsdelivr.net`/`unpkg.com`.

### request_schema.json — the caller contract
```json
{ "type": "object",
  "properties": { "payload": { "type": "object", "description": "JSON object to ingest into LogScale" } },
  "required": ["payload"] }
```
→ **The real sample reads `request.body.get("payload")`** (the article matches).
The foundry-skills *use-case doc* renamed it `data` — it's just a caller-defined key.

### functions/ingest/main.py (authentic behaviour)
- `data = request.body.get("payload")` → validate present.
- `json_binary = dumps(data).encode("utf-8")` (LogScale needs binary).
- Local-test header: `{"X-CS-APP-ID": os.environ["APP_ID"]}` when set.
- Service class (default): `FoundryLogScale(ext_headers=headers).ingest_data(data_file=BytesIO(json_binary))`.
- Uber class (`config.use_uber_class` or `USE_UBER_CLASS=true`): `APIHarnessV2().command("IngestDataV1", files=[("data_file", ("data_file", json_binary, "application/json"))], headers=headers)`.
- Returns `Response(code=result["status_code"], body=result["body"])`.

`requirements.txt`: `crowdstrike-foundry-function==1.1.4` + `crowdstrike-falconpy` (unpinned).

### Validate
Advanced event search over `#repo=foundry_{app_id}_applicationrepo` (1-2 min delay).

---

## B. `foundry-sample-ngsiem-importer` — "Threat Intel Import to NG-SIEM"

**Mechanism:** a scheduled function downloads OSINT feeds, converts them to CSV,
and **uploads them as NG-SIEM lookup files** — a *different* API from LogScale
ingest. **Use for:** reference/enrichment data (IOC lists) rather than event streams.

### manifest.yml (key parts, authentic)
```yaml
name: Threat Intel Import to NG-SIEM
vendor_products: [Next-Gen SIEM]
auth:
  scopes:
    - humio-auth-proxy:write      # ← different scope than app-logs:write
functions:
  - name: ti-import-to-ng-siem
    path: functions/ti-import-to-ng-siem
    handlers:
      - name: ti-import-bulk
        method: POST
        api_path: /ti-import-bulk
        workflow_integration: { system_action: true, tags: [Threat Intel Import to NG-SIEM] }
    language: python
workflows:
  - name: TI Import Scheduler
    path: workflows/TI_Import_Scheduler.yml
parsers: []
lookup_files: []
```

### The scheduled workflow (the poll-ingestion pattern, authentic)
```yaml
name: TI Import Scheduler
provision_on_install: true
trigger:
  event: Schedule
  schedule: { time_cycle: "0 3 */1 * *", tz: America/New_York }   # daily 03:00
  next: [ti_import_bulk_0d652ec1]
actions:
  ti_import_bulk_0d652ec1: { id: functions.ti-import-to-ng-siem.ti-import-bulk }
output_fields: [ ti_import_bulk_0d652ec1.FaaS.ti-import-to-ng-siem.ti-import-bulk.results ]
```
→ **This is the canonical "poll on a schedule" ingestion shape**: a `Schedule`
trigger (cron `time_cycle`) invokes a function action; results surface in the
workflow output/summary.

### functions/ti-import-to-ng-siem/main.py (authentic behaviour)
- `from falconpy import NGSIEM` and, per feed, `ngsiem.upload_file(lookup_file=<csv_path>, repository=repository)` — default `repository="search-all"`.
- Downloads each feed with `requests.get(url, timeout=60)`, parses lines (skips `#` comments), validates IPv4 with `ipaddress`, writes a CSV with **ECS-named headers**:
  - `dns.domain.name`, `file.hash.sha1`, `destination.ip`, `url.original` — i.e. **normalization to ECS/CPS happens in the CSV header choice**.
- Returns a per-file `results` list (success/skipped/error) with `status_code` checks.

`requirements.txt`: `crowdstrike-foundry-function==1.1.4`, `crowdstrike-falconpy`, `ipaddress==1.0.23`.

---

## The key takeaway — two ingestion mechanisms, pick by data type

| | LogScale event ingest | NG-SIEM lookup-file upload |
|---|---|---|
| FalconPy | `FoundryLogScale.ingest_data()` / `APIHarnessV2 IngestDataV1` | `NGSIEM().upload_file(lookup_file=, repository=)` |
| Scope | `app-logs:write` (`:read` to query) | `humio-auth-proxy:write` |
| Data shape | JSON events (binary) | CSV lookup table (ECS-named columns) |
| Lands in | `foundry_{app_id}_applicationrepo` | chosen repo (e.g. `search-all`) as a lookup file |
| Best for | streaming custom events | reference/enrichment lists (IOCs, allow-lists) |
| Trigger | UI form / API / webhook / schedule | schedule (cron workflow) shown here |

**Onboarding rule of thumb:** event/log stream from a custom source → LogScale
ingest; periodically-refreshed reference data → lookup-file upload. Both are
attested, both normalize to ECS/CPS field names.

## Provenance & source
Cloned `CrowdStrike/foundry-sample-logscale` and `foundry-sample-ngsiem-importer`
(`--depth 1`) 2026-07-23; files quoted above were read directly. See
`03-research/sources/2026-07-23-foundry-sample-apps.md`. Version-sensitive
(`manifest_version: 2023-05-09`, FDK 1.1.4).
