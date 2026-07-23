# foundry-platform — index

Reference on CrowdStrike Falcon NG-SIEM / Foundry concepts relevant to
onboarding custom log sources. **These files hold working knowledge grounded in
research; every runbook still re-verifies version-sensitive specifics at
generation time.** Entries note their source and confidence.

## Files

- `ngsiem-onboarding-model.md` — the end-to-end model: connectors, parsers, CrowdStrike Parsing Standard (CPS), ECS normalization, data flow. Grounded in official CrowdStrike Developer Center content.
- `foundry-functions-python.md` — Foundry Functions (Python FaaS): the `crowdstrike-foundry-function` SDK, `@func.handler`, Request/Response/APIError, FalconPy context auth, execution limits, app structure & Foundry CLI deploy. Relevant to **API/pull-based** custom ingestion. Grounded in CrowdStrike's official GitHub SDK/sample repos + PyPI.
- `logscale-ingest-via-functions.md` — **★ concrete custom-log-source ingestion path**: a Foundry Function writing custom data into a Falcon LogScale repo (FalconPy `FoundryLogScale.ingest_data` vs `APIHarnessV2`/`IngestDataV1`, `app-logs` scopes, repo `foundry_{app_id}_applicationrepo`, webhook/scheduled/batch patterns, CQL validation).
- `fusion-soar-http-actions.md` — no-code API integration from Fusion SOAR workflows (Cloud/CrowdStrike/On-Prem HTTP requests, API-key/OAuth2, templates, response limits). Fast path for API-based sources/enrichment.
- `foundry-collections.md` — schema-validated structured storage (`x-cs-indexable-fields`, `foundry collections create`, FalconPy `CustomStorage` CRUD, checkpointing for poll ingestion).
- `foundry-python-editor.md` — in-console Python editor workflow: handler registration, Preview-mode testing, function logs query, code-derived scope auto-detection.
- `publishing-certified-apps.md` — Foundry app lifecycle: certified-app publication via GitHub PR, cross-cloud distribution, versioning.
- `building-foundry-apps-with-claude-code.md` — the open-source `CrowdStrike/foundry-skills` Claude Code plugin (10 skills, `development-workflow` orchestrator, SKILL.md + use-case frontmatter pattern, CLI-guard hooks). Build tool + skill-file design reference.
- `foundry-cli-app-lifecycle.md` — authentic Foundry CLI build workflow extracted from the cloned `foundry-skills` orchestrator: `--no-prompt` discipline, scaffold order, validate-early, deploy-once/release, multi-cloud ID-stripping, manifest rules, function resource limits, use-case routing format.
- `foundry-app-basics.md` — first-app orientation: the four modes (Development / Preview / Deploy→Release / Install), entitlements & CID, interactive CLI flow, `foundry ui run` (port 25678), UI-extension **sockets**, versioning. The app-shell lifecycle that ingestion pieces plug into.
- `reference-sample-apps.md` — **★ two real official sample apps dissected**: `foundry-sample-logscale` (event ingest via `FoundryLogScale`, `app-logs:write`) and `foundry-sample-ngsiem-importer` (scheduled workflow → CSV lookup-file upload via `NGSIEM().upload_file`, `humio-auth-proxy:write`, ECS headers). The two distinct ingestion mechanisms + real manifest/function/workflow anatomy.
- (add more as research accumulates: collector.md, parser-language.md, etc.)

## How to grow this folder

When research for a runbook surfaces a durable, authentic platform fact
(not source-specific), capture it here with its citation and date, and note
version sensitivity. Source-specific findings go in the runbook + pattern
library, not here.
