# Foundry CLI — app lifecycle (scaffold → validate → deploy → release)

Authentic build workflow for a Foundry app (e.g. a custom-ingestion app),
extracted from the official `CrowdStrike/foundry-skills` `development-workflow`
orchestrator SKILL.md (v1.3.0, updated 2026-06-11), cloned & read 2026-07-23.
Version-sensitive; `foundry <cmd> --help` is the source of truth per release.

## Golden rules (from the orchestrator)

- **Always pass `--no-prompt`** on create/validate/deploy/release/etc. — omitting
  it causes `Error: EOF` in non-interactive environments. Supported on nearly all
  commands (`apps create/validate/deploy/release/delete`, `functions create`,
  `collections create`, `ui pages/extensions create`, `workflows create`,
  `api-integrations create`, `profile create`, `rtr-scripts create`).
- **Never `mkdir` app structure.** If a CLI command fails, fix the command and
  retry — manual dirs produce an invalid `manifest.yml`.
- **Run all `foundry apps *` / `foundry ui *` commands from the app root** (where
  `manifest.yml` lives); the CLI resolves paths from cwd. After `cd`-ing into a
  UI subdir to `npm install && npm run build`, `cd` back to root.
- **Don't hand-edit `manifest.yml`** except to rename on an "app name already
  exists" deploy failure. The CLI manages `path`, `entrypoint`, scopes, and IDs.
- **Don't edit `vite.config.js`** — the React blueprint is turnkey.

## Prerequisites

```bash
foundry version          # CLI installed
foundry profile active   # authenticated
foundry apps list        # avoid name collisions
```
Install (Homebrew, Linux/macOS): `brew tap crowdstrike/foundry-cli && brew install crowdstrike/foundry-cli/foundry`. (Collections need CLI **1.4.3+**.)

## Scaffold order (dependency order)

**Collections → Functions → Workflows → UI.** Write spec/schema files to `/tmp/`;
the CLI copies them in and writes generated IDs into `manifest.yml`.

```bash
foundry apps create --name "app-name" --description "desc" --no-prompt --no-git
cd app-name

foundry api-integrations create --name "MyApi" --spec /tmp/MyApi.yaml --no-prompt
foundry collections create --name "my_col" --schema /tmp/schema.json --no-prompt   # name: [A-Za-z0-9_] only
foundry apps validate --no-prompt        # VALIDATE EARLY — fail fast on bad specs/schemas
foundry functions create --name "my-fn" --language python \
  --handler-name process --handler-method POST --handler-path /api/process --no-prompt
foundry workflows create --name "My Workflow" --spec /tmp/wf.yml --no-prompt
foundry ui pages create --name "my-page" --from-template React --homepage --no-prompt
foundry ui extensions create --name "my-ext" --from-template React \
  --sockets "activity.detections.details" --no-prompt   # `foundry ui extensions list-sockets` to discover
```
`foundry apps validate` is a fast dry-run (specs/schemas only — not workflow
semantics or name uniqueness, which are checked at deploy).

## Build, deploy, release

```bash
# build each UI artifact, then return to app root
cd ui/pages/my-page && npm install && npm run build && cd ../../..

foundry apps deploy --no-prompt --change-type Patch --change-log "msg"   # deploy ONCE
foundry apps list-deployments                                            # poll status (no leading sleep)
foundry apps release --change-type Patch --deployment-id <id> --notes "..."   # release ONCE
foundry ui run   # serve UI locally; backend capabilities resolve from cloud (deploy them first)
```
**Deploy once, poll with `list-deployments`** — repeated `deploy` creates
duplicate deployments. There is no `list-releases` command.

## Multi-cloud (US-1/US-2/EU-1/…)

IDs are cloud-specific. To deploy to another cloud: back up the manifest, **strip
IDs** (`yq -i 'del(.. | select(has("id")).id) | del(.. | select(has("app_id")).app_id)' manifest.yml`),
`foundry profile activate --name <cloud-profile>`, deploy+release, then
**install from the App Catalog** (no auto-install; propagation takes minutes).

## Manifest: function block (reference)

```yaml
functions:
  - name: gather-evidence
    language: python
    path: "functions/gather-evidence"
    max_exec_duration_seconds: 30      # raise up to 900 for long work
    max_exec_memory_mb: 128
    handlers:
      - { name: process, method: POST, path: "/api/investigations/{id}/evidence" }
```
Function description ≤100 chars (alphanumeric). One function can expose multiple
handlers/endpoints (paths support `{param}`).

## Go vs Python functions

| | Go | Python |
|---|---|---|
| FDK | `github.com/CrowdStrike/foundry-fn-go` | `crowdstrike-foundry-function` |
| SDK | gofalcon | falconpy |
| PATCH | No | Yes |
| UI editor | No | Yes |

## The use-case routing pattern (design reference for our own agent)

The orchestrator **globs `use-cases/*.md` and matches the frontmatter
`description`** to the user's request, then loads that file for context. Use-case
file format:
```markdown
---
name: <use-case>
description: One-line trigger for pattern matching
source: https://www.crowdstrike.com/tech-hub/ng-siem/...
skills: [functions-development]
capabilities: [function]
---
## When to Use / ## Pattern / ## Key Code / ## Gotchas
```
Kept under ~150 lines, each with a `source:` URL. This is a clean, directly
reusable model for our own onboarding pattern-library/use-case routing.

## Source
`03-research/sources/2026-07-23-foundry-skills-repo.md` (cloned repo).
