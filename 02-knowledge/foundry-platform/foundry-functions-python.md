# Falcon Foundry Functions in Python (FaaS)

**Provenance:** The specific tech-hub article requested
(`crowdstrike.com/tech-hub/ng-siem/dive-into-falcon-foundry-functions-with-python/`)
returned **HTTP 403** to automated fetch (bot protection), so this file is
grounded in the **canonical primary sources that article is built on**, all of
which were fetched directly on 2026-07-23:
- CrowdStrike SDK repo `github.com/CrowdStrike/foundry-fn-python`
- CrowdStrike sample app `github.com/CrowdStrike/foundry-sample-functions-python`
- PyPI package `crowdstrike-foundry-function` (v1.1.4, 2026-02-24)

Treat the SDK/CLI specifics below as authentic but **version-sensitive** —
re-verify the exact API and CLI verbs against the current package/docs when
building for a client. Package status: community-driven, open-source, maintained
by CrowdStrike (not a formal supported CrowdStrike "product").

## What Foundry Functions are

Serverless (Function-as-a-Service) compute that runs **inside Falcon Foundry**.
You write Python handlers that expose HTTP endpoints; Foundry invokes them from
workflows (Fusion), UI extensions, API integrations, or direct API calls. This
is the "custom logic" building block of a Foundry app.

**Relevance to this agent's mission (log source onboarding):** a Foundry
Function is a legitimate **custom ingestion mechanism** — e.g. a scheduled/
workflow-triggered function that polls a vendor API (or webhook target) that has
no NG-SIEM connector, then writes events into a collection / forwards them for
parsing. Consider it when a custom source is **API/pull-based** rather than
push/syslog. Confirm the current ingest-write path per engagement.

## The SDK — `crowdstrike-foundry-function`

Install:
```bash
python3 -m pip install crowdstrike-foundry-function
```
- Python ≥ 3.9 (tested through 3.13). Latest at capture: **1.1.4**.
- Also called the **Function Development Kit (FDK)**.

### Core objects
- **`Function`** — the central wrapper. Get the singleton via `Function.instance()`.
  **Exactly one `Function` object per function implementation** (one or more
  handlers per `Function`, each handler = one endpoint).
- **`Request`** — incoming request. Fields:
  - `body` — payload, `dict[str, Any]`
  - `params` — `params.header` (headers) and `params.query` (query-string params)
  - `url` — request path relative to the function
  - `method` — HTTP verb
  - `access_token` — caller-supplied token
- **`Response`** — return type.
  - Success: `body` (dict) + `code` (HTTP status)
  - Error: `errors` (list of `APIError`) + `code`
- **`APIError`** — has `code` and `message`.

### The handler decorator
```python
@func.handler(method='POST', path='/my-resource')
```
- `method` — one of `GET | POST | PUT | PATCH | DELETE`.
- `path` — URL that triggers the handler; must be unique within the function.

Optional handler params (in order, after `Request`):
1. `config: Union[dict[str, Any], None]` — custom **encrypted** configuration data.
2. `logger: Logger` — Python logging instance for function logs.

### Running / local testing
```python
if __name__ == '__main__':
    func.run()          # starts a local HTTP server on port 8081
```
Or run a single request without a server:
```bash
python3 main.py --data ./request_payload.json
```

### Minimal example (authentic, from SDK README)
```python
from crowdstrike.foundry.function import Function, Request, Response, APIError

func = Function.instance()

@func.handler(method='POST', path='/my-resource')
def on_post(request: Request) -> Response:
    if 'name' not in request.body:
        return Response(code=400,
                        errors=[APIError(code=400, message='name field missing')])
    return Response(body={'result': f'Created {request.body["name"]}'},
                    code=200)

if __name__ == '__main__':
    func.run()
```

## Context Authentication with FalconPy

Inside a Foundry Function, **FalconPy Service Classes use context authentication
automatically** — you do NOT pass an `access_token`; Foundry supplies it at
execution time:
```python
from falconpy import Hosts
hosts_client = Hosts()   # authenticated by Foundry context
```
For **local** testing outside Foundry, set env vars:
- `FALCON_CLIENT_ID`
- `FALCON_CLIENT_SECRET`

## Execution limits (important for onboarding design)

**Corrected/expanded from the official `foundry-skills` repo (functions-development
SKILL.md, fetched 2026-07-23)** — the earlier "flat 15-minute limit" was
imprecise:

| Resource | Default | Maximum |
|---|---|---|
| Execution timeout | **30 s** | **900 s** (15 min) |
| Memory | 256 MB | 1 GB |
| Request payload | — | **124 KB** |
| Response payload | — | **120 KB** |
| Package size | — | 50 MB |
| Concurrent executions | — | 100 |

- **Runtime: Python 3.13** (manylinux_2_28 / glibc 2.28) — pick `requirements.txt` wheels compatible with that.
- The default timeout is only 30 s; you must **raise `max_exec_duration_seconds`** in the manifest (up to 900) for longer work.

Implication for API-poll ingestion: large backfills must be **paginated and
chunked** across invocations (see CrowdStrike's "API Pagination Strategies for
Falcon Foundry" article), and each response is capped at 120 KB — a single call
cannot run indefinitely or return unbounded data.

## Functions are a last resort (official guidance)

Before writing a function, prefer a simpler capability: **Collections** (storage),
**Workflows** (orchestration), **API Integrations / HTTP Actions** (external API
calls), **UI Extensions + foundry-js** (client-side fetch). Use a function only
for custom server-side logic those can't express.

## Calling a registered third-party API from a function

There is **no secrets manager** in Foundry. If the source/target API has an
OpenAPI spec, register it as an **API integration** in the manifest and call it
via FalconPy's `APIIntegrations().execute_command_proxy(...)` (platform manages
OAuth/rate-limit/audit). Never hardcode keys or raw-`requests` a third-party API
when an integration exists — exported apps expose env-var credentials.

## Returning arrays to a workflow

Wrap arrays in an object — `Response(body={'items': [...]})`, not `body=[...]` —
or workflow variable resolution breaks.

## App structure & deployment (from the sample app)

- **`manifest.yml`** — the primary app config. On a name conflict at deploy,
  change the app `name` to something unique to your CID in `manifest.yml`.
- **`/functions/<name>/main.py`** — one subdirectory per function, each with its
  own `main.py`. Sample functions: `hello` (greeting), `host-details` (FalconPy
  host lookup), `servicenow` (calls an API Integration via FalconPy), `log-event`
  (writes to a **collection**).
- Dependencies per function: `crowdstrike-foundry-function` + `FalconPy`.

### Foundry CLI deploy flow
```bash
foundry login
foundry apps deploy
foundry apps release
```
(authenticate → deploy the app → release it to the app catalog.)

### Permissions/scopes selected at `foundry login` (sample app)
- Create and run RTR scripts
- Create, execute and test workflow templates
- Create, run and view API integrations
- Create, edit, delete, and list queries

*(Scopes are app-specific — declare only what the function actually needs.)*

## Related building blocks referenced by the samples
- **Workflows (Fusion)** — invoke functions (test workflows call each sample fn).
- **Collections** — Foundry key/value/data storage a function can read/write.
- **UI extensions** — e.g. a sample extension on the **Endpoint detections** page.
- **API integrations** — external API calls surfaced to functions via FalconPy.

## Open items to verify per build (do not assume)
- Current SDK API surface & CLI verbs (`foundry apps deploy/release`) against the
  installed version.
- The exact, current way a function **writes events into NG-SIEM** for parsing
  (collection vs. HEC/ingest API vs. workflow) — confirm before designing a
  function-based ingestion runbook.
- Current `manifest.yml` schema fields and required scopes.

## Cited sources
See `03-research/sources/2026-07-23-foundry-functions-python.md`.
