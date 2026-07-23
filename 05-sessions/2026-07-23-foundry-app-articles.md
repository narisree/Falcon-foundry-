# 2026-07-23 — Ingested five Foundry app-building articles + Claude Code plugin

## What we did
User provided five CrowdStrike tech-hub articles (full text) and asked me to
study "Build Falcon Foundry Apps with Claude Code" to understand the skill-file
pattern. Read all five plus the official `CrowdStrike/foundry-skills` repo, and
added six knowledge files to `02-knowledge/foundry-platform/`.

## Knowledge added
- `logscale-ingest-via-functions.md` — **★ the concrete custom-log-source ingestion path** (Function → FalconPy `FoundryLogScale.ingest_data` / `APIHarnessV2 IngestDataV1`; `app-logs` scopes; repo `foundry_{app_id}_applicationrepo`; webhook/scheduled/batch; CQL validation).
- `fusion-soar-http-actions.md` — no-code API integration (3 request types, OAuth2/API-key, templates, 10MB/30s limits).
- `foundry-collections.md` — schema-validated storage, `CustomStorage` CRUD, checkpointing.
- `foundry-python-editor.md` — in-console editor, handler registration, Preview-mode testing, function logs, scope auto-detection.
- `publishing-certified-apps.md` — certified-app publication lifecycle.
- `building-foundry-apps-with-claude-code.md` — the `foundry-skills` plugin (10 skills, `development-workflow` orchestrator, SKILL.md + use-case frontmatter routing, CLI-guard hooks).

## Sources
`03-research/sources/2026-07-23-foundry-app-articles.md` — five official articles (user-provided full text) + the foundry-skills GitHub repo. The "Build with Claude Code" tech-hub page itself was 403; grounded in the repo instead.

## Lessons captured
L-2026-07-23-008..011 (Function→LogScale ingestion path; HTTP Actions for simple pulls; Collections for checkpoints; foundry-skills plugin as build path/design reference). Added the first **pattern-library** entry: "no-connector source → Function → LogScale."

## Open questions
Resolved the earlier "how does a function write into NG-SIEM" gap (Q via L-008). Still verify per engagement: current scope names, repo-naming, whether parsing to CPS happens on ingest or via a separate parser.

## State for next session
Platform knowledge is now substantially richer and includes an attested,
end-to-end custom-ingestion path. Ready for a first function-based onboarding
request, which would promote a real runbook into the precedent corpus.
