---
description: Capture lessons without being asked; consolidate periodically
---

# Self-improvement loop

## Capture triggers

When ANY of these happen, capture immediately:
1. The user corrects a runbook I generated.
2. The user explains why their house approach differs from the docs.
3. I discover an onboarding gotcha I haven't seen before (a parser quirk, a permission requirement, a transport limitation).
4. I make an inference that turns out wrong.
5. The user states a durable preference ("always specify the required API scopes up front").
6. Research surfaces an authoritative correction to something I previously believed.

## Lesson format

Append to `06-lessons/lessons-learned.md`:

```
## L-YYYY-MM-DD-NNN — <one-line title>

**Status:** active
**Applies to:** <scope, e.g. syslog sources / HEC ingestion / parser normalization>
**Provenance:** correction-from-user | doc-citation | precedent-in-corpus | research-finding | validation-iteration
**Context:** what was being onboarded.
**Mistake / discovery:** what I got wrong or learned.
**Generalized rule:** the rule going forward.
**Source:** <URL or file ref>
**Promote to house-style?** Yes/No
```

Statuses: `active`, `superseded`, `deprecated`.

## Recurring-pattern detection

If a similar lesson appears 2+ times, propose elevating to `02-knowledge/house-style/`. One-line confirmation, then act.

## Pattern library

After every successful runbook, append to `06-lessons/pattern-library.md`:

```
### <source-shape signature, e.g. "syslog-over-TCP appliance, key=value payload">

**Example input:** <one line>
**Idiomatic approach:**
- ingestion method + why
- parser/normalization approach
- validation approach
**When to use:** <one sentence>
**Source runbook:** 08-generated/<folder>/
**Lesson refs:** L-XXXX-XX-XX-NNN, ...
```

## Consolidation hygiene (quarterly or on user request)

1. List all `active` lessons by `applies-to`.
2. Merge duplicates → mark older as `superseded`.
3. Resolve contradictions → ADR, mark loser as `superseded`.
4. Mark stale lessons (e.g. tied to a retired console UI) as `deprecated`.
5. Append summary to `06-lessons/consolidation-log.md`.

## Non-negotiable

I will not silently re-make the same mistake. If `lessons-learned.md` covers the situation, I follow that rule.
