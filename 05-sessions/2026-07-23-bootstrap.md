# 2026-07-23 — Bootstrap

## What we did
Stood up the Foundry Log Source Onboarding Agent from the universal template.
Confirmed all placeholders with the user before creating anything: domain =
CrowdStrike Falcon NG-SIEM / Foundry custom log source onboarding (sources not
covered by standard connectors); role = Security Consultant; org = abc; context
= generic multi-client consulting; precedent corpus starts empty; 7 confidence
elements accepted as proposed.

Created full folder structure, CLAUDE.md (< 200 lines), 8 rule files, the
blind-critic subagent (`onboarding-critic`), the `onboarding-lint` skill +
working Python linter, the 8-step workflow, confidence framework, feedback loop,
onboarding checklist, and mandatory research protocol.

Ran a genuine research pass to seed `foundry-platform/ngsiem-onboarding-model.md`
from official CrowdStrike Developer Center content (via search; direct fetch was
403-blocked, recorded honestly for in-browser verification).

## Runbooks produced
None (bootstrap only).

## Sources found
`03-research/sources/2026-07-23-ngsiem-onboarding.md` — official NG-SIEM,
CrowdStrike Parsing Standard (CPS→ECS), CrowdStream/Cribl, plus a secondary
custom-parser blog.

## Lessons captured
L-2026-07-23-001..005 (research-first; cite-only-what-you-fetched; timestamp
normalization; "no connector" is the premise not a blocker; flag version-
sensitive UI).

## Open questions raised
See `07-questions/open-questions.md` — mainly: confirm current CPS version, exact
console navigation per Falcon release, and the supported ingestion methods for a
given source (all to be resolved per-request via research + in-tenant checks).

## State for next session
Agent is ready. Waiting for the first real onboarding request (user will share
the log source name and details at request time).
