# Research sources — Falcon Foundry Functions in Python

Captured 2026-07-23 while ingesting the requested article
`crowdstrike.com/tech-hub/ng-siem/dive-into-falcon-foundry-functions-with-python/`.
That tech-hub URL returned **HTTP 403** to direct automated fetch, so the
knowledge was grounded in the canonical primary sources below (all directly
fetched and verified).

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/dive-into-falcon-foundry-functions-with-python/
- Title: Dive Into Falcon Foundry Functions With Python
- Publisher: CrowdStrike (official tech hub)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: the requested article; overview/walkthrough of building Foundry Functions in Python.
- Reliability note: **NOT fetched — HTTP 403** (bot protection). Grounded instead in the primary sources it is based on. Re-read in a browser to confirm any narrative specifics.

---

- URL: https://github.com/CrowdStrike/foundry-fn-python
- Title: foundry-fn-python — Foundry Function SDK for Python
- Publisher: CrowdStrike (official GitHub org)
- Date accessed: 2026-07-23
- Type: official-crowdstrike (primary source)
- What it establishes: package `crowdstrike-foundry-function`; `Function.instance()`; `@func.handler(method, path)`; `Request`/`Response`/`APIError` fields; optional `config`/`logger` handler params; `func.run()` local server on port 8081; `--data` single-request testing; FalconPy context authentication; local env vars `FALCON_CLIENT_ID`/`FALCON_CLIENT_SECRET`; minimal example code.
- Reliability note: official primary source, directly fetched. Version-sensitive.

---

- URL: https://github.com/CrowdStrike/foundry-sample-functions-python
- Title: foundry-sample-functions-python — sample Foundry app
- Publisher: CrowdStrike (official GitHub org)
- Date accessed: 2026-07-23
- Type: official-crowdstrike (primary source)
- What it establishes: app structure (`manifest.yml`, `/functions/<name>/main.py`); sample functions (hello, host-details, servicenow, log-event); Foundry CLI flow `foundry login` → `foundry apps deploy` → `foundry apps release`; login scopes; workflows/collections/UI-extension/API-integration usage.
- Reliability note: official primary source, directly fetched.

---

- URL: https://pypi.org/project/crowdstrike-foundry-function/
- Title: crowdstrike-foundry-function (PyPI)
- Publisher: CrowdStrike / PyPI
- Date accessed: 2026-07-23
- Type: official-crowdstrike (package registry)
- What it establishes: latest version 1.1.4 (2026-02-24); Python ≥3.9 (through 3.13); FDK; core classes `Function`/`Request`/`Response`/`APIError`; `@func.handler`; port-8081 local server.
- Reliability note: directly fetched. Authoritative for version/support.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/write-and-test-falcon-foundry-functions-with-the-new-python-editor/
- Title: Write and Test Falcon Foundry Functions With the New Python Editor
- Publisher: CrowdStrike (official tech hub)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: browser-based Python editor to write/edit/test/deploy functions in-console; execution limits (15-min timeout; 256 MB default memory, up to 1 GB).
- Reliability note: summary-only via search (not directly fetched) — verify specifics in browser.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/api-pagination-strategies-for-falcon-foundry-functions-and-workflows/
- Title: API Pagination Strategies for Falcon Foundry Functions and Workflows
- Publisher: CrowdStrike (official tech hub)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: pagination/chunking approach for functions+workflows (relevant to API-poll ingestion within the 15-min limit).
- Reliability note: referenced via search — read in browser before relying on specifics.
