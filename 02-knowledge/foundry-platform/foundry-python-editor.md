# Falcon Foundry — in-console Python editor, testing & logs

Complements `foundry-functions-python.md`. Covers the browser-based editor
workflow, handler registration, scope auto-detection, testing, and function
logging — the practical loop for authoring a function that ingests/enriches a
custom source.

**Provenance:** CrowdStrike tech-hub "Write and Test Falcon Foundry Functions
with the New Python Editor" (Matt Raible, 2026-04-16), full text provided by
user 2026-07-23; corroborated by `foundry-sample-functions-python`.
Version-sensitive. Editor supports **Python only** (Go still needs the Foundry CLI).

## Deploying the sample to follow along

**Foundry > Templates**, search "python", find **Functions with Python**,
**Deploy** → **Release** → **View in catalog** → **Install**. Installing matters:
**FalconPy-based functions need a real app installation for context-aware auth.**

## Editor layout & required files

File list (left) + code editor (right). Every Python function needs:
- `main.py` — handler code
- `requirements.txt` — dependencies, e.g.:
  ```
  crowdstrike-foundry-function==1.1.4
  crowdstrike-falconpy
  ```
Empty folders can't be saved. Additional files/folders allowed.

## Handler patterns (authentic)

`hello` (no FalconPy):
```python
from crowdstrike.foundry.function import Function, Request, Response, APIError
FUNC = Function.instance()

@FUNC.handler(method="POST", path="/hello")
def on_post(request: Request) -> Response:
    if "name" not in request.body:
        return Response(code=400, errors=[APIError(code=400, message="missing name from request body")])
    return Response(body={"greeting": f"Hello {request.body['name']}!"}, code=200)
```
`host-details` (FalconPy `Hosts()`, no creds — context auth):
```python
from falconpy import Hosts
falcon = Hosts()
response = falcon.get_device_details(ids=host_id)   # check response["status_code"]
```

## Registering handlers (required)

Handlers in code **don't auto-appear**. In the **Handlers** tab → **Add Handler**:
set HTTP method, path, name, description, and optionally input/output JSON schemas.
- **Share with workflows** toggle → lets Fusion SOAR workflows call the handler;
  the handler name becomes the workflow action name (make it unique/descriptive).
- (Editor "Phase 2" was slated to auto-detect handlers from code.)

## Testing sequence

- Must **Deploy** first (no test before the function runs in the cloud).
- App not installed → enable **Preview mode**: **Developer tools (`</>`) > Preview mode**, pick app+version, then use the **Test** tab.
- App installed → test directly.
- **Limitation:** FalconPy functions (e.g. `host-details`) need the app **fully installed** — Preview mode's auth won't generate real credentials. Non-FalconPy (`hello`) works in Preview mode.
- Unit tests exist in the sample but running them needs a local Python env.

## Function logging

Add `logger: Logger` to the handler signature; FDK injects it:
```python
from logging import Logger
@FUNC.handler(method="POST", path="/host-info")
def on_post(request: Request, logger: Logger) -> Response:
    logger.info(f"Host ID: {request.body.get('host_id')}")
```
`logger.info/error/warning/...` supported. **Function logs** button opens NG-SIEM
Advanced event search with a prebuilt query:
```
#repo = "foundry" | "#event_simpleName" = FunctionLogMessage | "fn_id" = <your-function-id>
```
Logs are ingested, so expect a short delay. Each event carries level, timestamp,
function id, and invocation trace id.

## API scopes auto-detection

Importing a FalconPy service class → editor auto-detects needed scopes. In the
**Runtime Config** tab, code-derived scopes (origin "Code derived") appear for the
whole service class (e.g. `Hosts` → `devices`, `host-group`). Follow least
privilege: uncheck unused (e.g. `:write`) — code-derived can be unchecked but not
deleted; manually added scopes ("manual selection") can be deleted.
- Works for service classes (`Hosts`, `Detects`, `Incidents`, …). **Does NOT work
  for the Uber class `APIHarnessV2`** — declare those scopes manually.

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
