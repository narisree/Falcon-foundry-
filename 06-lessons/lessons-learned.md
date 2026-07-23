# Lessons learned — append-only, consulted before EVERY generation

Newest at top. Every runbook generation reads this file first. Format defined in
`.claude/rules/self-improvement.md`.

---

## L-2026-07-23-001 — Research the internet before writing, always

**Status:** active
**Applies to:** all novel sources (no close precedent)
**Provenance:** doc-citation (user's founding requirement)
**Context:** agent bootstrap.
**Mistake / discovery:** LLMs will happily produce a confident, plausible
onboarding runbook entirely from memory — including invented console paths and
connector names. For custom log sources this is especially dangerous because the
correct steps are source- and version-specific.
**Generalized rule:** For any source without a close precedent, run live
WebSearch/WebFetch research first; write second. Record sources in
`03-research/sources/`. No runbook from memory alone.
**Source:** user requirement; `02-knowledge/onboarding-standards/research-protocol.md`
**Promote to house-style?** Yes (already a standing convention).

---

## L-2026-07-23-002 — Cite only URLs you actually retrieved

**Status:** active
**Applies to:** all citations
**Provenance:** doc-citation
**Context:** bootstrap; official CrowdStrike docs returned 403 to automated fetch.
**Mistake / discovery:** It's tempting to write a plausible-looking
`developer.crowdstrike.com/...` URL from pattern memory. That's a fabricated
citation — worse than no citation. During bootstrap, several official pages
could only be reached via search summaries, not direct fetch; those were
recorded honestly as "summary-only, verify in browser."
**Generalized rule:** Only cite a URL you actually opened (or a search result
you actually saw). If you couldn't retrieve it, say so and mark for
verification. Never construct a link.
**Source:** `.claude/rules/citation-hierarchy.md`
**Promote to house-style?** Yes.

---

## L-2026-07-23-003 — Timestamps are the #1 silent normalization bug

**Status:** active
**Applies to:** parsing/normalization
**Provenance:** doc-citation (domain knowledge)
**Context:** bootstrap seeding of normalization mappings.
**Mistake / discovery:** epoch-seconds vs. epoch-millis, missing timezone, and
non-ISO syslog date strings cause events to land at the wrong time while the
runbook still "looks" correct and passes a shallow lint.
**Generalized rule:** Always address timestamp format, timezone, and precision
explicitly against the real sample. Never assume.
**Source:** `02-knowledge/normalization-mappings/common-transforms.md`
**Promote to house-style?** Yes (standing convention #6).

---

## L-2026-07-23-004 — "No connector exists" is the defining condition, not a blocker

**Status:** active
**Applies to:** scoping
**Provenance:** precedent-in-corpus (project definition)
**Context:** bootstrap.
**Mistake / discovery:** These requests exist precisely because the standard
NG-SIEM connector catalog doesn't cover the source. The right move is to design
the custom path (ingestion method + CPS-compliant parser + normalization), not
to report "no connector available."
**Generalized rule:** Treat absence of a catalog connector as the starting
assumption; the deliverable is the custom onboarding path.
**Source:** `profile.md`, `01-project/overview.md`
**Promote to house-style?** No (it's the project premise).

---

## L-2026-07-23-006 — When the official article is 403-blocked, ground in its primary sources

**Status:** active
**Applies to:** research when a requested official page can't be fetched
**Provenance:** research-finding
**Context:** user asked to ingest a CrowdStrike tech-hub article on Foundry Functions with Python; the tech-hub URL returned HTTP 403 to automated fetch.
**Mistake / discovery:** The naive failure would be to either give up or to
reconstruct the article's content from memory (fabrication). The right move:
find the **canonical primary sources the article is based on** — here CrowdStrike's
own GitHub repos (`foundry-fn-python`, `foundry-sample-functions-python`) and the
PyPI package — which ARE fetchable, and ground the knowledge in those. Record the
403 honestly in provenance.
**Generalized rule:** A blocked official page is not a dead end. Pivot to the
underlying primary sources (official GitHub, package registries, referenced
docs), fetch those directly, and flag the blocked page as "not fetched, verify
in browser." Never fill the gap from memory.
**Source:** `02-knowledge/foundry-platform/foundry-functions-python.md`; `03-research/sources/2026-07-23-foundry-functions-python.md`
**Promote to house-style?** Yes.

---

## L-2026-07-23-007 — Foundry Functions are a valid custom API-poll ingestion path

**Status:** active
**Applies to:** ingestion-method selection for API/pull-based sources
**Provenance:** research-finding
**Context:** studying Foundry Functions (Python FaaS).
**Mistake / discovery:** For a custom source with no connector that is
**API/pull-based** (poll a vendor REST API, or receive a webhook), a Foundry
Function can do the fetch/normalize step — but it has hard limits (15-min
timeout, 256 MB→1 GB memory), so large pulls must be paginated/chunked across
invocations (per CrowdStrike's pagination guidance).
**Generalized rule:** When choosing an ingestion method (workflow Step 5),
consider a Foundry Function for API/pull sources; account for the execution
limits and confirm the current function→NG-SIEM write path before committing.
**Source:** `02-knowledge/foundry-platform/foundry-functions-python.md`
**Promote to house-style?** No (candidate; revisit after first function-based runbook).

---

## L-2026-07-23-008 — A Foundry Function → FoundryLogScale is a first-class custom ingestion path

**Status:** active
**Applies to:** ingestion-method selection for sources with no NG-SIEM connector
**Provenance:** research-finding (user-provided official article + sample repo)
**Context:** studied "Ingesting Custom Data into Falcon LogScale with Foundry Functions."
**Mistake / discovery:** Previously the concrete "how" of custom ingestion was an
open question. It's now attested: a Foundry Function can write arbitrary JSON into
a Falcon LogScale repo via FalconPy — `FoundryLogScale.ingest_data(data_file=BytesIO(...))`
(Service Class, recommended) or `APIHarnessV2.command("IngestDataV1", files=...)`
(Uber Class). Requires `app-logs:read`/`app-logs:write` scopes; deployed functions
use context auth. Ingested data is searchable in NG-SIEM under
`#repo=foundry_{app_id}_applicationrepo` (1-2 min indexing delay).
**Generalized rule:** For a no-connector source at workflow Step 5: push/webhook →
Function `/webhook` handler → ingest; API/pull → scheduled workflow → Function
polls (paginate within the 15-min limit, checkpoint via a Collection) → ingest.
Validate via an Advanced event search over the app repo.
**Source:** `02-knowledge/foundry-platform/logscale-ingest-via-functions.md`
**Promote to house-style?** Yes (candidate ingestion pattern; confirm after first real runbook).

---

## L-2026-07-23-009 — Prefer HTTP Actions over a custom app for simple API pulls

**Status:** active
**Applies to:** ingestion/enrichment for API-based sources
**Provenance:** research-finding (user-provided official article)
**Context:** "Build API Integrations with Fusion SOAR HTTP Actions."
**Mistake / discovery:** Not every API source needs a Foundry Function/app. Fusion
SOAR HTTP Actions call any REST API no-code (Cloud/CrowdStrike/On-Prem), with 130+
templates, OAuth2/API-key auth. Limits: response ≤10 MB and must be a JSON object
(not array); 30s per-request timeout.
**Generalized rule:** When the fetch is a straightforward REST call, propose an
HTTP Action (fast, no deploy) and only escalate to a Function/app when you need
custom transforms, a UI, or LogScale ingest of a custom schema.
**Source:** `02-knowledge/foundry-platform/fusion-soar-http-actions.md`
**Promote to house-style?** No (candidate).

---

## L-2026-07-23-010 — Use Collections for checkpoint state in poll-based ingestion

**Status:** active
**Applies to:** parsing/ingestion resilience for scheduled pulls
**Provenance:** research-finding (user-provided official article)
**Context:** "Getting Started with Falcon Foundry Collections."
**Mistake / discovery:** Poll-based ingestion risks duplicate/missed events without
durable checkpoints. Collections (FalconPy `CustomStorage`: PutObject / SearchObjects
[metadata only] / GetObject [bytes]) with `x-cs-indexable-fields` (≤10) are the
platform-native store for a last-processed-timestamp checkpoint.
**Generalized rule:** Any scheduled/incremental ingestion runbook should specify a
checkpoint Collection and the read-checkpoint → fetch-since → ingest → write-checkpoint loop.
**Source:** `02-knowledge/foundry-platform/foundry-collections.md`
**Promote to house-style?** No (candidate).

---

## L-2026-07-23-011 — The foundry-skills Claude Code plugin is the fastest authentic build path

**Status:** active
**Applies to:** tooling recommendations when a runbook implies building a Foundry app
**Provenance:** research-finding (official repo `CrowdStrike/foundry-skills`)
**Context:** user asked to understand "Build Foundry Apps with Claude Code" / the skill file.
**Mistake / discovery:** CrowdStrike open-sourced a Claude Code plugin
(`/plugin install crowdstrike-falcon-foundry`) with 10 skills and a
`development-workflow` orchestrator that scaffolds/validates/deploys via the
Foundry CLI (`--no-prompt` enforced by a CLI-guard hook). Its `use-cases/*.md`
frontmatter-description matching is a clean skill-routing design.
**Generalized rule:** When a deliverable requires actually building a Foundry app,
reference this plugin and the specific sub-skill; do not hand-roll CLI steps we
haven't attested. It's also a design reference for our own skill/use-case routing.
**Source:** `02-knowledge/foundry-platform/building-foundry-apps-with-claude-code.md`
**Promote to house-style?** No.

---

## L-2026-07-23-012 — Foundry Function limits: 30 s default / 900 s max (not a flat 15-min), + payload caps

**Status:** active (supersedes the imprecise limit note in L-2026-07-23-007)
**Applies to:** function-based ingestion design
**Provenance:** research-finding (official `foundry-skills` functions-development SKILL.md, cloned repo)
**Context:** cloned CrowdStrike/foundry-skills and read the functions skill.
**Mistake / discovery:** My earlier files framed a flat "15-minute" function
timeout. The authentic limits are **timeout 30 s default / 900 s max** (must raise
`max_exec_duration_seconds`), **request payload ≤124 KB, response ≤120 KB**,
package ≤50 MB, 100 concurrent, memory 256 MB→1 GB, **Python 3.13** runtime.
**Generalized rule:** Cite the table, not "15 min". Design ingestion to the 120 KB
response cap and raise the timeout explicitly; paginate/chunk and checkpoint.
**Source:** `02-knowledge/foundry-platform/foundry-cli-app-lifecycle.md`, `foundry-functions-python.md`
**Promote to house-style?** No.

---

## L-2026-07-23-013 — Prefer API integration + execute_command_proxy over raw HTTP in functions

**Status:** active
**Applies to:** functions that call a third-party API (e.g. to pull a source's data)
**Provenance:** research-finding (official `foundry-skills` functions-development SKILL.md)
**Context:** studied the functions skill's credential guidance.
**Mistake / discovery:** Foundry has **no secrets manager**. If the third-party
API has an OpenAPI spec, register it as an **API integration** and call it from the
function via FalconPy `APIIntegrations().execute_command_proxy(definition_id, operation_id, ...)`.
Raw `requests`/env-var keys work but are stored unencrypted and leak in app exports.
**Generalized rule:** For a poll-based ingestion function, route external calls
through a registered API integration + the proxy; reserve raw HTTP for APIs with
no spec, and flag the credential-exposure risk when unavoidable.
**Source:** `02-knowledge/foundry-platform/foundry-functions-python.md`
**Promote to house-style?** No.

---

## L-2026-07-23-014 — Two distinct custom-ingestion mechanisms: LogScale event ingest vs NG-SIEM lookup-file upload

**Status:** active
**Applies to:** ingestion-method selection (workflow Step 5)
**Provenance:** precedent-in-corpus (official sample apps foundry-sample-logscale, -ngsiem-importer)
**Context:** read both sample apps' real manifests and function code.
**Mistake / discovery:** There isn't one "ingest" API — there are (at least) two,
chosen by data type:
1. **Event stream** → FalconPy `FoundryLogScale.ingest_data(BytesIO(json))` (or `APIHarnessV2 IngestDataV1`), scope `app-logs:write`, lands in `foundry_{app_id}_applicationrepo`.
2. **Reference/lookup data** → FalconPy `NGSIEM().upload_file(lookup_file=csv, repository=...)`, scope `humio-auth-proxy:write`, uploads a CSV lookup file to a chosen repo (e.g. `search-all`).
**Generalized rule:** Classify the source's data first: streaming events → LogScale
ingest; periodically-refreshed reference lists (IOCs, allow-lists) → lookup-file
upload. Pick the matching FalconPy class + scope; don't assume one path fits both.
**Source:** `02-knowledge/foundry-platform/reference-sample-apps.md`
**Promote to house-style?** Yes (candidate; core ingestion decision).

---

## L-2026-07-23-015 — Normalize to ECS/CPS at the point of ingestion (CSV headers / JSON keys)

**Status:** active
**Applies to:** parsing/normalization
**Provenance:** precedent-in-corpus (foundry-sample-ngsiem-importer)
**Context:** the importer writes CSV with headers `destination.ip`, `file.hash.sha1`, `dns.domain.name`, `url.original`.
**Mistake / discovery:** Normalization to the ECS/CPS data model isn't only a
downstream parser concern — the sample bakes ECS field names directly into the
CSV column headers it uploads. The field names you emit ARE the normalization.
**Generalized rule:** When a function/lookup produces the data, choose ECS/CPS
field names for keys/headers up front (per CPS Module/Vendor guidelines), rather
than emitting vendor-native names and normalizing later.
**Source:** `02-knowledge/foundry-platform/reference-sample-apps.md`
**Promote to house-style?** Yes (reinforces standing convention #7).

---

## L-2026-07-23-016 — Scheduled poll ingestion = a Schedule-trigger workflow calling a function

**Status:** active
**Applies to:** poll-based ingestion runbooks
**Provenance:** precedent-in-corpus (foundry-sample-ngsiem-importer TI_Import_Scheduler.yml)
**Context:** the importer's workflow uses `trigger.event: Schedule` with `time_cycle: "0 3 */1 * *"`.
**Mistake / discovery:** The concrete "run it on a schedule" mechanism is a
Foundry **workflow** with a `Schedule` trigger (cron `time_cycle`, `tz`,
`provision_on_install: true`) whose action id is `functions.<fn>.<handler>`;
results surface via `output_fields`/`summary`.
**Generalized rule:** For any periodic pull, specify a Schedule-trigger workflow
(cron + tz) invoking the ingest function; note the function's 30s/900s timeout and
checkpoint via a Collection for incremental pulls.
**Source:** `02-knowledge/foundry-platform/reference-sample-apps.md`
**Promote to house-style?** No (candidate).

---

## L-2026-07-23-017 — Propagate attested facts into operational files, not just knowledge

**Status:** active
**Applies to:** self-improvement / knowledge management
**Provenance:** correction-from-user
**Context:** after ingesting many Foundry articles into `02-knowledge/`, the user
asked whether important notes had been added to the skills / CLAUDE.md files.
They hadn't — knowledge sat in reference files the agent only reads on demand.
**Mistake / discovery:** Capturing knowledge in `02-knowledge/` is necessary but
not sufficient. Facts that should shape EVERY runbook must also live where the
agent acts: the always-loaded **CLAUDE.md** (quick reference), the **onboarding-lint**
rubric + `lint.py` (enforceable checks), and the **onboarding-critic** (blind
checks). Added: CLAUDE.md ingestion quick-reference; lint codes E.MECHMISMATCH,
S.SCOPEMATCH, S.ECSEMIT, F.WRONGLIMIT (two wired into `lint.py`); a critic
mechanism-coherence check.
**Generalized rule:** When research yields a fact that changes how runbooks are
built or checked, update the operational files in the same session — CLAUDE.md
for always-on guidance, SKILL.md/lint.py for gates, the critic for blind review —
not just the knowledge base.
**Source:** `CLAUDE.md`, `.claude/skills/onboarding-lint/`, `.claude/agents/onboarding-critic.md`
**Promote to house-style?** Yes.

---

## L-2026-07-23-005 — Flag version-sensitive console paths

**Status:** active
**Applies to:** UI/version accuracy
**Provenance:** research-finding
**Context:** bootstrap; CrowdStrike renames features (Humio→LogScale) and moves console menus between releases.
**Mistake / discovery:** A console path lifted from a dated blog may no longer
exist. Presenting it as current risks the consultant hitting a dead end in front
of a client.
**Generalized rule:** Annotate any console navigation with its source date and a
"verify current path in your Falcon release" note when the source isn't current.
**Source:** `02-knowledge/foundry-platform/ngsiem-onboarding-model.md`
**Promote to house-style?** Yes (standing convention #5).
