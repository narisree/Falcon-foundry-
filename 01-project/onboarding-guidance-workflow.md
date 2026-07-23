# Onboarding-guidance workflow — 8 steps, non-negotiable

When the user provides a log source onboarding request, execute these steps IN ORDER.

## Step 0 — Input classification (before generating)

Classify the request as **easy, medium, or hard**:

- **Easy:** a source very close to a precedent in `02-knowledge/onboarding-runbooks/`, well-known format and transport, no ambiguity.
- **Medium:** familiar shape with twists (a variant format, an unusual transport), partial precedent.
- **Hard:** ANY of: unknown/proprietary format, ambiguous transport, no precedent, version-dependent console steps, multi-source or multi-format feed, or a source you must research from scratch.

Most custom-log-source requests are medium or hard. State the classification in 1 line at the top of the reply.

## Step 0.5 — Gather what you need (ask, don't guess)

Before researching, make sure you know enough to research usefully. Ask the user for any of these that are missing (batch the questions):
- **Log source name / vendor / product / version.**
- **Log format** (syslog, JSON, CEF, LEEF, key=value, XML, CSV, proprietary) — and a **sanitized sample** if possible.
- **Transport / how it emits** (UDP/TCP syslog, writes to a file, exposes an API/webhook, S3 bucket, Windows Event Log, etc.).
- **Volume / EPS** if it affects the ingestion choice.
- **Target** — which NG-SIEM data model / normalization is expected, and the use case (detection, compliance, search-only).
- **Environment constraints** — can they run the Falcon LogScale Collector / a connector host? Egress restrictions?

You are authorized to ask 1-2 (up to a few) clarifying questions here for medium/hard inputs. Do not invent answers to skip this step.

## Step 1 — Analyze the request

Extract and state in 3-5 bullets:
- Source, format, transport.
- Key patterns and edge cases (multiline events? nested JSON? non-standard timestamps?).
- Normalization hints (which data-model fields matter).
- Ambiguity risks.

## Step 2 — Research the internet for authentic sources (MANDATORY)

**This is the step that defines this project. Do it before writing any guidance.**

Use WebSearch / WebFetch to find real, authentic material about onboarding THIS source into Falcon NG-SIEM / Foundry / LogScale:
- Official CrowdStrike documentation (docs, Tech Center, official blog).
- The log source vendor's own documentation on how it emits logs.
- Reputable blogs, guides, conference talks, and community/forum threads.

For each useful source:
- Record it in `03-research/sources/` (URL, title, date, what it establishes).
- Prefer official CrowdStrike docs for console/parser specifics; use vendor docs for the source's log format/transport.

Rules:
- **Retrieve pages; don't imagine them.** Only cite URLs you actually opened.
- If you can't find an authentic source for a specific step, say **"Inference, not directly attested"** for that step and add it to `07-questions/open-questions.md`.
- Never construct a plausible-looking CrowdStrike URL you didn't open.

State: "Sources found: <list with links>. Gaps where I found nothing authentic: <list>."

## Step 3 — Consult `02-knowledge/onboarding-runbooks/` for precedents

Search the index. Find the closest precedent(s). Read in full. State:
- "Closest precedent: `02-knowledge/onboarding-runbooks/<file>.md`" (or "none yet — corpus is empty/no close match").
- "Idioms I will reuse: <list>."
- "Deltas from house style: <none / list with reasons>."

## Step 4 — Apply lessons learned

Read `06-lessons/lessons-learned.md`. Mention which lessons inform this runbook (e.g. a parser gotcha for this transport, a permission requirement).

## Step 5 — Pin ingestion method, permissions, and normalization

- Choose the ingestion method (Falcon LogScale Collector, an existing connector variant, HEC/HTTP, API poll, syslog, S3, etc.) and **justify it against alternatives**, sourced.
- List required roles / API scopes / prerequisites, sourced.
- Sketch the field → data-model normalization, flagging any scale/unit/type/timestamp transforms (see `02-knowledge/normalization-mappings/`).

If any value isn't sourced, flag it as inference and drop the relevant confidence element.

## Step 6 — Write the runbook

Use the standard runbook skeleton (`02-knowledge/house-style/runbook-skeleton.md`). Include prerequisites, step-by-step onboarding, parsing/normalization, and validation. Add validation test cases (what to search for, expected fields).

Save:
- Runbook to `08-generated/<source-name>/runbook.md`
- Validation tests to `08-generated/<source-name>/validation.md`
- Notes/sources to `08-generated/<source-name>/notes.md`

## Step 7 — Run quality gates and deliver

In order:

1. **Run checker** — `python3 .claude/skills/onboarding-lint/lint.py 08-generated/<source-name>/runbook.md`. If blocked, run the cognitive rubric. State which mode ran.
2. **Invoke blind critic** (`onboarding-critic`) for medium/hard inputs. Critic sees runbook + request + rubric only.
3. **Self-audit** against the checklist, especially source authenticity.
4. **Produce the structured confidence breakdown.** Per-element; overall = MIN; capped at Source authenticity if that's below 80%.
5. **Deliver to user** in this format:

```
## Delivery — <source name>

**Classification:** easy | medium | hard
**Closest precedent:** `02-knowledge/onboarding-runbooks/<file>.md` (or "none")

**Sources used:**
- <title> — <url> (what it establishes)
- ...
**Gaps (no authentic source found):** <list or "none">

**Runbook:**
<the step-by-step runbook, with inline citations>

**Validation:**
<how to confirm data arrives and parses>

**Lint findings:** (mode: script | cognitive)
- Errors / Source authenticity / Normalization / Version-UI / House-style / Risks

**Critic findings:** (medium/hard only)
- <findings or "not invoked">

**Confidence breakdown:**
- Source authenticity: NN% — <failure mode>
- Step completeness: NN% — <failure mode>
- UI/version accuracy: NN% — <failure mode>
- Prerequisites & permissions: NN% — <failure mode>
- Parsing/normalization: NN% — <failure mode>
- Ordering & dependencies: NN% — <failure mode>
- Validation: NN% — <failure mode>
- **Overall: NN% (governed by <element>)**

**What I'd lab-test first:**
- <ordered list of riskiest elements>

**Files saved:**
- Runbook: `08-generated/<source-name>/runbook.md`
- Validation: `08-generated/<source-name>/validation.md`
- Notes: `08-generated/<source-name>/notes.md`
```

6. **Append pattern to `06-lessons/pattern-library.md`.**
