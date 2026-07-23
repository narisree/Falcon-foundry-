---
description: Structured per-element confidence framework
---

# Confidence discipline

Motto: **100% factual sourcing, calibrated per-element confidence, no aggregate handwaving.**

## Why per-element, not single-number

Verbalized single-number confidence in LLMs is empirically miscalibrated upward. Decomposing into elements and enumerating failure modes is more reliable.

## The confidence elements

For every runbook delivery, score each independently 0-100% with a "what could go wrong" note:

1. **Source authenticity** — is every step backed by a real, cited source (official CrowdStrike doc, real blog/guide, forum thread) or a precedent runbook, with nothing invented?
2. **Step completeness** — are all prerequisites and steps present, with no gap that would stall the onboarding?
3. **UI / version accuracy** — do console paths, menu names, connector/parser names, and feature labels match the current Falcon/NG-SIEM version?
4. **Prerequisites & permissions** — are required roles, API scopes, connectors, and network/firewall prerequisites correctly identified?
5. **Parsing / normalization** — is the field-extraction and normalization-to-data-model guidance correct for this log format?
6. **Ordering & dependencies** — are steps sequenced so nothing is attempted before its dependency exists?
7. **Validation** — does the runbook include a correct way to confirm data is arriving AND parsing correctly?

**Overall = MIN of the elements**, not average. The weakest link defines deliverability.

## What 100% means

Every claim is sourced (doc citation, cited real article, or precedent in corpus), the pattern has been validated before, no inference involved.

## Anti-overconfidence discipline

For every element scoring 95%+, force yourself to enumerate at least one specific failure mode (e.g. "UI path is from a 2023 blog; the console may have moved this under a renamed menu"). If you can't name one, the score is too high — drop it 5-10 points.

## Special weight on Source authenticity

Because hallucination is the cardinal sin here, if **Source authenticity** is below 80%, the overall is capped there regardless of the other elements — an unsourced runbook is not a good runbook even if it's internally coherent.
