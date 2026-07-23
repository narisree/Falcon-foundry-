# 2026-07-23 — First-app article + propagating facts into operational files

## What we did
Added the "A Practical Guide to Building a Falcon Foundry App for the First Time"
article to the knowledge base, then acted on the user's audit question — pushing
the attested Foundry facts out of `02-knowledge/` reference files and into the
files the agent actually acts from.

## Knowledge added
- `foundry-app-basics.md` — the four modes (Development/Preview/Deploy→Release/Install), entitlements & CID, interactive CLI flow, `foundry ui run` port **25678**, UI-extension **sockets**, versioning (minor/patch auto, major manual), Angular `<base>` gotcha.
- Source: `03-research/sources/2026-07-23-foundry-app-basics.md`.

## Operational propagation (the gap the user flagged)
- **CLAUDE.md** — new "Foundry custom-ingestion quick reference" (always-loaded): the two ingestion mechanisms + scopes + repo, HTTP-Actions alt, scheduled-poll/checkpoint, corrected function limits, ECS-at-emit. Still 92 lines (<200).
- **onboarding-lint SKILL.md** — new checks E.MECHMISMATCH, S.SCOPEMATCH, S.ECSEMIT, F.WRONGLIMIT.
- **lint.py** — implemented `check_mechanism_scope` (S.SCOPEMATCH) and `check_foundry_function_limits` (F.WRONGLIMIT); verified both fire on a bad sample.
- **onboarding-critic.md** — new "Ingestion-mechanism coherence" blind check.

## Lessons captured
L-2026-07-23-017 — propagate attested facts into operational files (CLAUDE.md /
SKILL.md / lint.py / critic), not just the knowledge base. Promote-to-house-style: yes.

## Audit answer (for the record)
All user-provided articles are now ingested: functions-python, LogScale ingest,
HTTP Actions, Collections, Python editor, certified apps, build-with-Claude-Code,
and now first-app — plus the cloned foundry-skills repo and two sample apps. Key
facts are now reflected in CLAUDE.md, the lint rubric+script, and the critic.

## State for next session
Knowledge and gates are aligned. Ready for a real onboarding request.
