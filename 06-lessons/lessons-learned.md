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
