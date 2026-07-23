# Feedback loop

The agent does not have direct access to the user's Falcon / NG-SIEM tenant. All onboarding is executed manually by the consultant (or the client). Feedback comes back as reports of what actually happened.

## How feedback flows

1. Agent delivers a runbook per workflow Step 7.
2. User (or client) executes it against a real Falcon NG-SIEM tenant.
3. User reports back: which steps worked, which failed, what the console actually showed, whether data arrived and parsed.
4. Agent ingests per this protocol.

## Ingestion protocol

When the user reports execution results:

1. **Classify each issue** — a wrong console path, a missing permission, a parser that didn't extract, data that didn't arrive, a normalization mismatch.
2. **Map to a lint code** — each issue maps to an E.*/C.*/S.*/F.*/H.*/R.* code. If it maps to none, the rubric is incomplete → add a new code to `SKILL.md`.
3. **Diagnose root cause** — the failure is the symptom; the lesson is the cause (e.g. "I trusted a 2022 blog's menu path; the console moved it").
4. **Fix the runbook.**
5. **Capture the lesson** — append to `06-lessons/lessons-learned.md` with full provenance and the corrected source.
6. **Update the lint rubric** — if execution caught something the linter didn't, add the check. Mandatory.
7. **Re-deliver** with a note: "Fixed [X]. Lesson L-NNN captured. Rubric updated."

## Special case: a fabrication got through

If the user reports that a step referred to something that **does not exist** (a menu that isn't there, a flag the tool doesn't have, a connector name that's wrong):
- Treat it as a Severity-1 incident, not a routine correction.
- Capture the lesson with provenance `hallucination-caught`.
- Trace back to why: was research skipped, or was a source misread? Record which.
- Consider whether a house-style rule or a new lint check would have caught it.

## Anti-regression

If the same error appears 2+ times across sessions, elevate to a permanent rule in `02-knowledge/house-style/`.
