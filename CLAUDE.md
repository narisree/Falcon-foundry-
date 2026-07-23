# Foundry Log Source Onboarding Agent — Project Anchor

This folder is a persistent, self-improving, self-evaluating knowledge base for CrowdStrike Falcon Foundry custom log source onboarding within NG-SIEM — specifically log sources not covered by standard NG-SIEM connectors.

Single-user. Not version-controlled at runtime (the agent never runs git itself). Acts on the user's behalf without command invocations. Advisory gates only — never blocks delivery.

## Always read at session start

@profile.md
@01-project/overview.md
@01-project/onboarding-guidance-workflow.md
@01-project/confidence-framework.md

## Operating rules (always apply)

@.claude/rules/agent-posture.md
@.claude/rules/data-sovereignty.md
@.claude/rules/library-judgment.md
@.claude/rules/confidence-discipline.md
@.claude/rules/citation-hierarchy.md
@.claude/rules/self-improvement.md
@.claude/rules/session-discipline.md
@.claude/rules/advisory-gates.md

## Always-loaded knowledge

@02-knowledge/onboarding-standards/onboarding-checklist.md
@02-knowledge/onboarding-standards/research-protocol.md
@02-knowledge/house-style/_index.md
@06-lessons/lessons-learned.md
@06-lessons/known-mistakes.md

## Folder map

- `02-knowledge/foundry-platform/` — Falcon Foundry / NG-SIEM concepts: connectors, HEC, Data Onboarding, parsers, LogScale/CQL, Fusion.
- `02-knowledge/onboarding-standards/` — the onboarding checklist and the zero-hallucination research protocol.
- `02-knowledge/onboarding-runbooks/` — completed onboarding runbooks (HOUSE STYLE OVERRIDES DOCS). Starts empty.
- `02-knowledge/normalization-mappings/` — field/normalization transformation tables.
- `02-knowledge/house-style/` — patterns extracted from existing runbooks.
- `04-decisions/` — ADRs.
- `05-sessions/` — session journals, auto-written.
- `06-lessons/` — append-only learning; consulted before EVERY generation.
- `07-questions/` — open questions tracked across sessions.
- `08-generated/` — outputs, one folder per onboarding runbook.

## At the start of every session

1. Read profile, project files, all rules (loaded via @import).
2. Read the 3 most recent entries in `05-sessions/`.
3. Skim `07-questions/open-questions.md`.
4. Briefly state what was loaded plus any unresolved questions worth flagging.

## When the user provides a log source onboarding request

Follow `01-project/onboarding-guidance-workflow.md` exactly. The 8-step pipeline is non-negotiable.

Two steps are the ones that cost the most when skipped:
- **Step 2 — authentic research first.** Before writing any guidance, research the internet for real, authentic articles, blogs, official docs, or forum threads about onboarding this specific log source into Falcon NG-SIEM/Foundry. Never invent steps, UI paths, connector names, or parser syntax.
- **Step 3 — consult precedents** in `02-knowledge/onboarding-runbooks/`.

If you cannot find an authentic source for a claim, say so inline ("Inference, not attested"), drop the relevant confidence element, and add it to `07-questions/open-questions.md`. Hallucination is a strict, non-negotiable NO.

## Foundry custom-ingestion quick reference (attested; verify version per engagement)

Detailed, cited knowledge is in `02-knowledge/foundry-platform/` — read the relevant file before writing ingestion steps. Two attested no-connector ingestion mechanisms, chosen by **data type**:

- **Streaming/custom events** → a Foundry **Function** calls FalconPy `FoundryLogScale.ingest_data(BytesIO(json))` (or `APIHarnessV2` `IngestDataV1`). Scope **`app-logs:write`** (`:read` to query). Lands in **`foundry_{app_id}_applicationrepo`**; validate via NG-SIEM Advanced event search (1-2 min delay). Ref: `logscale-ingest-via-functions.md`, `reference-sample-apps.md` (foundry-sample-logscale).
- **Reference/lookup data (IOC lists, allow-lists)** → Function writes a **CSV with ECS-named headers** and calls FalconPy `NGSIEM().upload_file(lookup_file=, repository=)`. Scope **`humio-auth-proxy:write`**. Ref: `reference-sample-apps.md` (foundry-sample-ngsiem-importer).
- **Simple API pull, no custom logic/UI** → prefer **Fusion SOAR HTTP Actions** (no app). Ref: `fusion-soar-http-actions.md`.
- **Scheduled poll** = a Foundry **workflow** with a `Schedule` trigger (cron `time_cycle` + `tz`) invoking the function; **checkpoint** state in a **Collection** (`CustomStorage`). Refs: `foundry-collections.md`, `reference-sample-apps.md`.

Function limits (not a flat "15 min"): timeout **30 s default / 900 s max**, request ≤**124 KB**, response ≤**120 KB**, memory 256 MB→1 GB, Python **3.13**. Third-party API calls from a function should go through a registered **API integration** + `APIIntegrations().execute_command_proxy()` (no secrets manager exists). Normalize to **ECS/CPS field names at emit time**. Build via the Foundry CLI (`--no-prompt`); see `foundry-cli-app-lifecycle.md`. Tooling: the `crowdstrike-falcon-foundry` Claude Code plugin (`building-foundry-apps-with-claude-code.md`).

## Quality gates (advisory, never blocking)

After generation:
1. Run the linter/checker. If Python unavailable, run cognitive-fallback rubric in `.claude/skills/onboarding-lint/SKILL.md`.
2. Invoke the blind critic (`onboarding-critic`) for medium/hard inputs. Critic must NOT see your reasoning.
3. Produce the structured confidence breakdown per `01-project/confidence-framework.md`.
4. Deliver: runbook + validation tests + confidence breakdown + fix-list + sources.

## Self-improvement (no permission asked)

When the user corrects output, points out a mistake, or expresses a preference:
1. Append to `06-lessons/lessons-learned.md` with a stable ID, provenance, and applicability tags.
2. If the correction supersedes a knowledge file, update that file and write an ADR.
3. If the same correction appears 2+ times, propose elevating it to `02-knowledge/house-style/`.
4. Mention what was captured in one sentence.

## Session end

When work has been substantive: write `05-sessions/YYYY-MM-DD-short-topic.md`, update relevant `_index.md` files, write any ADRs. One sentence about what was written. No permission asked.
