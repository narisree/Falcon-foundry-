# Research sources — official Foundry sample apps (cloned)

Cloned 2026-07-23 (`--depth 1`) to scratchpad and read directly; durable anatomy
extracted to `02-knowledge/foundry-platform/reference-sample-apps.md`. Clones are
ephemeral. Both MIT-licensed, official CrowdStrike.

---

- URL: https://github.com/CrowdStrike/foundry-sample-logscale
- Title: foundry-sample-logscale — "Custom Data Ingestion to LogScale"
- Type: official-crowdstrike (primary source, directly read)
- Files read: manifest.yml, functions/ingest/main.py, functions/ingest/request_schema.json, functions/ingest/requirements.txt.
- Establishes: event ingest to the app LogScale repo via FalconPy `FoundryLogScale.ingest_data(BytesIO)` (default) or `APIHarnessV2.command("IngestDataV1", files=...)`; scopes `app-logs:read/write`; `config.use_uber_class` toggle; manifest handler keys `api_path`, `request_schema`/`response_schema`, `workflow_integration`; caller field `payload` (per request_schema); UI submit page with CSP allow-list; FDK 1.1.4.
- Reliability: official primary source; version-sensitive (manifest_version 2023-05-09).

---

- URL: https://github.com/CrowdStrike/foundry-sample-ngsiem-importer
- Title: foundry-sample-ngsiem-importer — "Threat Intel Import to NG-SIEM"
- Type: official-crowdstrike (primary source, directly read)
- Files read: manifest.yml, functions/ti-import-to-ng-siem/main.py, functions/.../requirements.txt, workflows/TI_Import_Scheduler.yml.
- Establishes: **lookup-file** ingestion via FalconPy `NGSIEM().upload_file(lookup_file=, repository=)` (default repo `search-all`); scope `humio-auth-proxy:write` (distinct from app-logs); scheduled workflow (`trigger.event: Schedule`, `time_cycle: "0 3 */1 * *"`, tz America/New_York) invoking `functions.ti-import-to-ng-siem.ti-import-bulk`; OSINT feeds downloaded with `requests`, parsed, written to CSV with **ECS-named headers** (`destination.ip`, `file.hash.sha1`, `dns.domain.name`, `url.original`); IPv4 validation via `ipaddress`; per-file results; FDK 1.1.4 + `ipaddress==1.0.23`.
- Reliability: official primary source; version-sensitive.
- OSINT feeds referenced (for awareness): botvrij.eu, rules.emergingthreats.net, dan.me.uk tor list, urlhaus.abuse.ch.
