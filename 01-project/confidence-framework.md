# Confidence framework

## Why per-element

A single confidence number is empirically miscalibrated upward in LLMs. Decomposing into independent elements with explicit failure-mode enumeration is more reliable AND more useful — the user knows exactly where to focus lab testing.

## The elements (7)

1. **Source authenticity** — is every step backed by a real, cited source (official CrowdStrike doc, real blog/guide, vendor doc, forum thread) or a precedent runbook, with nothing invented?
2. **Step completeness** — are all prerequisites and steps present, no gap that would stall the onboarding?
3. **UI / version accuracy** — do console paths, menu names, connector/parser names, and feature labels match the current Falcon / NG-SIEM version?
4. **Prerequisites & permissions** — are required roles, API scopes, connectors, and network/firewall prerequisites correctly identified?
5. **Parsing / normalization** — is field extraction and normalization-to-data-model correct for this log format?
6. **Ordering & dependencies** — are steps sequenced so nothing is attempted before its dependency exists?
7. **Validation** — does the runbook include a correct way to confirm data is arriving AND parsing correctly?

## Scoring rubric

- **100%** — every claim sourced, pattern previously validated in a precedent runbook, no inference.
- **95%** — sourced, close precedent, minor variation.
- **85-90%** — sourced, but one element involves inference or an unverified sample.
- **70-80%** — multiple inferences, or a novel source where research was thin, or one critical element untested.
- **<70%** — significant inference; recommend clarifying questions and lab testing before rollout.

**Overall = MIN of elements**, not average.

## The Source-authenticity cap

Because hallucination is the cardinal sin, **if Source authenticity < 80%, overall is capped at that value** regardless of the other elements. A well-structured but poorly-sourced runbook is not trustworthy.

## When confidence drops below threshold

- **Overall < 80%:** offer 1-2 clarifying questions but still deliver.
- **Overall < 60%:** strongly recommend clarifying and lab-testing before any client rollout. Still deliver.
- Never refuse delivery on confidence grounds. Advisory only.

## Anti-overconfidence discipline

For every element scoring 95%+, enumerate at least one specific failure mode. Examples:
- *UI/version accuracy 95%:* "Console path is from a Q1 2024 blog; CrowdStrike may have renamed the menu — flagged 'verify current path'."
- *Parsing/normalization 95%:* "Regex validated against the one sample provided; a multiline variant could break it."

If you can't name a failure mode, the score is too high — drop it 5-10 points.
