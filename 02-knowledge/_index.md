# 02-knowledge — index (the agent's brain)

- `foundry-platform/` — Falcon NG-SIEM / Foundry platform concepts for onboarding: the connector/parser/CPS/ECS onboarding model; **Foundry Functions (Python)**; **★ LogScale ingest via a Function** (the concrete no-connector ingestion path); **Fusion SOAR HTTP Actions** (no-code API pull); **Collections** (checkpoint/config storage); the **in-console Python editor** workflow; **certified-app publishing**; and the **foundry-skills Claude Code plugin** (build tool + skill-file design reference). Grounded in official CrowdStrike sources + user-provided tech-hub articles; version-sensitive specifics re-verified per runbook.
- `onboarding-standards/` — the onboarding checklist (the spine of every runbook) and the mandatory research protocol.
- `onboarding-runbooks/` — completed runbooks = the precedent corpus and house style. **Starts empty**; fills as real onboardings are done.
- `normalization-mappings/` — field/normalization transform tables (timestamps, severity, host/IP, action, type coercion).
- `house-style/` — patterns every runbook follows; overrides generic docs.

## Status

Bootstrap seed. Precedent corpus empty. Platform reference seeded from research
on 2026-07-23 (see `03-research/sources/`). Grow via the self-improvement loop.
