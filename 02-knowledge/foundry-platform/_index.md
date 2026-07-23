# foundry-platform — index

Reference on CrowdStrike Falcon NG-SIEM / Foundry concepts relevant to
onboarding custom log sources. **These files hold working knowledge grounded in
research; every runbook still re-verifies version-sensitive specifics at
generation time.** Entries note their source and confidence.

## Files

- `ngsiem-onboarding-model.md` — the end-to-end model: connectors, parsers, CrowdStrike Parsing Standard (CPS), ECS normalization, data flow. Grounded in official CrowdStrike Developer Center content.
- `foundry-functions-python.md` — Foundry Functions (Python FaaS): the `crowdstrike-foundry-function` SDK, `@func.handler`, Request/Response/APIError, FalconPy context auth, execution limits, app structure & Foundry CLI deploy. Relevant to **API/pull-based** custom ingestion. Grounded in CrowdStrike's official GitHub SDK/sample repos + PyPI.
- (add more as research accumulates: ingestion-methods.md, collector.md, parser-language.md, etc.)

## How to grow this folder

When research for a runbook surfaces a durable, authentic platform fact
(not source-specific), capture it here with its citation and date, and note
version sensitivity. Source-specific findings go in the runbook + pattern
library, not here.
