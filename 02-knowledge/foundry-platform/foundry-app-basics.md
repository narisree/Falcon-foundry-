# Falcon Foundry app basics — modes, lifecycle, UI extensions, sockets

Foundational orientation for anyone building their first Foundry app. Complements
`foundry-cli-app-lifecycle.md` (the non-interactive/orchestrator view) with the
interactive beginner flow, the app **modes**, entitlements, and UI-extension
**sockets**.

**Provenance:** CrowdStrike tech-hub "A Practical Guide to Building a Falcon
Foundry App for the First Time" (Matt Raible, 2026-06-26), full text provided by
user 2026-07-23. Reference code: `github.com/CrowdStrike/foundry-quickstart`.
Version-sensitive.

## What Foundry is

CrowdStrike's **low-code** application platform for building apps, extensions, and
API integrations on Falcon — and for ingesting third-party data into NG-SIEM. A
no-code **App Builder** is stated as coming.

## Entitlements & CID

- **Falcon Prevent or Insight XDR** → build/deploy **one** Foundry app at no extra cost.
- **NG-SIEM or Foundry** → 1+ apps depending on entitlement.
- You work against a **CID** (Customer ID). To avoid developing in production, create a **developer CID**. A common gotcha: a dev CID has no detections/incidents, so UI-extension testing needs a CID that has them (or seed test detections).

## The four modes (important mental model)

| Mode | What it does | How |
|---|---|---|
| **Development** | Run the app on your local machine, live-editing, viewable in the Falcon UI | toggle the `</>` (Developer tools) icon on; `foundry ui run` |
| **Preview** | View a *deployed* app in the Falcon UI *before* releasing | Developer tools → Preview mode on (Development off) |
| **Deploy → Release** | Publish a deployed app into the **App catalog** | `foundry apps deploy` then `foundry apps release` |
| **Install** | Install a released app from the App catalog | Foundry > App catalog → Install |

## Minimal lifecycle (interactive CLI)

```bash
foundry login          # → "Authorize Foundry CLI"; creates a CLI profile + API client id/secret
foundry profile activate   # switch profiles/CIDs
foundry apps create        # prompts: templates? / Name / Description / Use Case → creates manifest.yml only
cd <app>
foundry ui extensions create   # prompts: template (Vanilla JS / React / Angular) / Name / Description / Sockets
foundry ui run             # local dev server on PORT 25678 (distinct from a function's 8081)
foundry apps deploy        # prompts change type (Major/Minor/Patch) + changelog
foundry apps release       # change type + version + release notes  (or App manager > Release app)
# then Install from Foundry > App catalog
```
- `manifest.yml` is the **deployment descriptor**; new subdirectories appear as you add capabilities.
- Name collision on deploy → rename `name` in `manifest.yml`.
- **Versioning:** minor & patch releases auto-install to users; **major** releases must be **manually accepted** in the App catalog.
- Discover any command with `foundry <cmd> --help` / `-h`.

## UI extensions & sockets

A **UI extension** renders inside predefined areas of existing Falcon pages. Those
areas are **sockets**. Example: socket **"Endpoint detection details"** → the
extension shows on **Endpoint security > Monitor > Endpoint detections**, in the
detection details panel. (Discover socket IDs with `foundry ui extensions
list-sockets`.) Extensions can also render on CrowdScore incidents, host
management, XDR detections, workflow executions. Standalone **pages**
(`foundry ui pages create`) appear under **Custom Apps** in the nav.

Extension scaffold (Vanilla JS):
```
ui/extensions/<Name>/
├── LICENSE  README.md
└── src/ { app.js, index.html }
```
React and Angular also work as UI extensions. *Angular gotcha:* Foundry's HTML
modification can force push-based routing over hash-based; removing the `<base>`
tag resolves it.

## Where this fits onboarding

Onboarding runbooks are usually about **ingestion** (see
`logscale-ingest-via-functions.md`, `reference-sample-apps.md`), but a runbook may
add a **UI submit/status page or extension** (as the LogScale sample does). This
file supplies the app-shell lifecycle those pieces plug into.

Other capabilities the article flags (see dedicated files where they exist):
API Integrations (OpenAPI import + Go/Python FaaS), Collections, Dashboards,
Workflows & RTR scripts.

## Cited source — see `03-research/sources/2026-07-23-foundry-app-basics.md`
