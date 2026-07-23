# Ingesting custom data into Falcon LogScale via a Foundry Function

**This is a concrete, authentic custom-log-source ingestion path** — directly on
this agent's mission. When a source has no NG-SIEM connector and is API/pull or
push/webhook based, a Foundry Function can receive/fetch the data and write it
into a Falcon LogScale repository, where it becomes searchable in NG-SIEM.

**Provenance:** CrowdStrike tech-hub article "Ingesting Custom Data into Falcon
LogScale with Falcon Foundry Functions" (Matt Raible, 2026-06-23), full text
provided by the user 2026-07-23; corroborated by the official sample repo
`github.com/CrowdStrike/foundry-sample-logscale`. Version-sensitive — re-verify
scopes, class names, and repo-naming against current FalconPy/Foundry docs.

## Architecture

```
UI form / API caller / webhook / scheduled workflow
        │  (HTTP POST with JSON payload)
        ▼
Foundry Function  ──uses FalconPy──►  Falcon LogScale ingest API
        │                                     │
        └── validates + converts JSON→binary  ▼
                                    Falcon LogScale repository
                                    (searchable in NG-SIEM)
```

Pieces: the **Foundry Function** processes/ingests; the **FalconPy SDK** talks to
the LogScale API; a **Falcon LogScale repository** stores the data; optionally a
**UI extension** provides a submit form. Note: LogScale is the data foundation
for NG-SIEM, so anything ingested this way is searchable in NG-SIEM.

## The two FalconPy ingest approaches

### Service Class — `FoundryLogScale` (recommended)
Purpose-built, type-safe:
```python
from falconpy import FoundryLogScale
from io import BytesIO
json_file = BytesIO(json_binary)
api_client = FoundryLogScale(ext_headers=headers)   # ext_headers carries X-CS-APP-ID for local test
result = api_client.ingest_data(data_file=json_file)
```

### Uber Class — `APIHarnessV2` (flexible, more boilerplate)
```python
from falconpy import APIHarnessV2
file_tuple = [("data_file", ("data_file", json_binary, "application/json"))]
api_client = APIHarnessV2()
result = api_client.command("IngestDataV1", files=file_tuple, headers=headers)
```
The exact operation name is `IngestDataV1`. Use the Service Class for most cases;
the Uber Class only for advanced/newer endpoints.

Switch between them via `manifest.yml` config (deployed) or an env var (local):
```yaml
config:
  use_uber_class: false   # true → APIHarnessV2
```
```bash
export USE_UBER_CLASS=true   # local override
```

## The ingest handler (authentic, abridged)

```python
from io import BytesIO
from json import dumps
from crowdstrike.foundry.function import APIError, Function, Request, Response
from falconpy import FoundryLogScale, APIHarnessV2

FUNC = Function.instance()

@FUNC.handler(method="POST", path="/ingest")
def on_create(request: Request, config: dict, logger: Logger) -> Response:
    data = request.body.get("payload")
    if not data:
        return Response(code=400, errors=[APIError(code=400, message="missing data from request body")])
    json_binary = dumps(data).encode(encoding="utf-8")   # LogScale needs binary
    # ... choose Service vs Uber class, then ingest ...
    return Response(code=result["status_code"], body=result["body"])
```
Key detail: **LogScale ingest requires the JSON converted to binary** (`dumps(data).encode("utf-8")`), wrapped in `BytesIO` for the Service Class.

> **Field-name note:** the **actual `foundry-sample-logscale` app uses
> `request.body.get("payload")`** (its `request_schema.json` requires `payload`),
> matching the tech-hub article. Only the `foundry-skills` *use-case doc*
> abstracted the key to `data`. It's a caller-defined key — match whatever the
> ingesting caller/UI actually sends. (Verified against the cloned sample repo,
> 2026-07-23; see `reference-sample-apps.md`.)

## Required manifest scopes

```yaml
auth:
  scopes:
    - app-logs:read     # required for querying
    - app-logs:write    # required for ingestion
```
Inside a deployed function, FalconPy uses **context-aware auth** — no credentials
in code. `ext_headers`/`X-CS-APP-ID` is only needed for local testing.

## Querying the ingested data in NG-SIEM

Go to **Next-Gen SIEM > Advanced event search**. The Foundry app's repo is named:
```
foundry_{app_id}_applicationrepo
```
Example queries (CQL / LogScale):
```
event_type=phishing_attempt | #repo=foundry_<app_id>_applicationrepo
event_type=custom_alert severity=high
event_type=custom_alert | groupBy(severity) | count()
# correlate custom data with Falcon telemetry:
event_type=custom_alert severity=high | join({#event_simpleName=DetectionSummaryEvent}, field=aid)
```
Data may take **1-2 minutes** to index/appear.

## Local testing

1. **Support and resources > API Clients and Keys** → Create API client with the
   **App Logs** scope (Read + Write).
2. Export env and app id (app_id comes from `manifest.yml` after a deploy):
   ```bash
   export FALCON_CLIENT_ID=... ; export FALCON_CLIENT_SECRET=... ; export APP_ID=...
   ```
3. `cd functions/ingest && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
4. `python main.py` → local server on **localhost:8081**
   *(The published article renders the host as `https://www.crowdstrike.com:8081`,
   which is a doc-templating artifact for localhost — inference, flagged. The SDK
   README states the local server runs on port 8081.)*
   Or `foundry functions run` to run in Docker (random port).

## Extension patterns the article calls out (relevant to onboarding)

- **Webhook integration** — add a second handler `@FUNC.handler(method="POST", path="/webhook")` to receive pushes from external systems, transform, then ingest. → good for push sources with no connector.
- **Scheduled ingestion** — trigger the function on a schedule via a Foundry **workflow** to poll a vendor API periodically (threat-intel feeds, etc.). → the API-poll ingestion pattern. Combine with **collections** for checkpointing (see `foundry-collections.md`) and **pagination** (see notes on the 15-min function limit in `foundry-functions-python.md`).
- **Batch ingestion** — accept an array and ingest in one call for throughput.
- **Schema validation** — validate required fields at the function boundary (define schemas in `manifest.yml`) before ingest.

## Where this fits the onboarding workflow

At workflow Step 5 (pin ingestion method), for a **custom source with no
connector**:
- Push/webhook source → Function `/webhook` handler → `FoundryLogScale.ingest_data`.
- API/pull source → scheduled workflow → Function polls API (paginate, checkpoint) → ingest.
Then normalize/parse per the CPS/ECS model and validate via an Advanced event
search over `foundry_{app_id}_applicationrepo`.

## Verify per engagement
- Current ingest scope names (`app-logs:read/write`) and the `IngestDataV1` op.
- The exact repo-naming convention in the client's release.
- Whether parsing/normalization to CPS happens on ingest or via a separate parser.

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
