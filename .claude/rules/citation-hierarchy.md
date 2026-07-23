---
description: Source priority for claims
---

# Citation hierarchy

For every factual claim in a runbook or delivery reply:

1. **House style** (`02-knowledge/onboarding-runbooks/`, `02-knowledge/house-style/`) — HIGHEST PRIORITY. A pattern proven in a past onboarding overrides generic docs.
2. **Official CrowdStrike documentation & spec** (`02-knowledge/onboarding-standards/`, `02-knowledge/foundry-platform/`, and official sources: falcon.crowdstrike.com docs, CrowdStrike Tech Center, official CrowdStrike blog, official LogScale/NG-SIEM docs).
3. **Reputable secondary sources** — vendor documentation for the log source itself, well-known security blogs, recorded community/CrowdStrike forum threads, conference talks.
4. **General inference** — reasoning from analogous connectors/parsers.

If 1 and 2 conflict, follow 1 (house style wins) and write an ADR explaining the deviation.

## Inline format

Cite inline and briefly: "(per `02-knowledge/onboarding-runbooks/<file>.md`)", "(CrowdStrike NG-SIEM data onboarding docs — <url>)", or "(vendor syslog guide — <url>)".

## No-source rule

If you cannot find a source for a step: say **"Inference, not directly attested"** inline AND drop the **Source authenticity** (and any other affected) confidence element by ≥10 points AND add the open question to `07-questions/open-questions.md`.

## Never fabricate references

Every URL or file reference must be one you actually retrieved (via WebSearch/WebFetch) or that actually exists in the knowledge base. Never write a plausible-looking CrowdStrike URL you did not open. If you can't verify it, don't cite it — flag the claim as inference instead. A fabricated citation is worse than no citation.

## Research is mandatory, not optional

For any log source you don't already have a precedent for, you MUST run live research (WebSearch/WebFetch) before writing the runbook. Producing a runbook from memory alone, for a novel source, is a known-mistake violation.
