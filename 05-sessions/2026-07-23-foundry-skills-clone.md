# 2026-07-23 — Cloned CrowdStrike/foundry-skills and extracted CLI/build knowledge

## What we did
User asked to clone `CrowdStrike/foundry-skills`. `add_repo` refused (cross-owner
add not supported this session), so cloned the public repo directly via git into
the scratchpad (`--depth 1`, exit 0). Read the orchestrator skill, the functions
skill, the logscale-ingestion use-case, and the use-case README, then extracted
durable knowledge into the persistent base (the clone itself is ephemeral).

## Knowledge added / changed
- **New** `foundry-cli-app-lifecycle.md` — authentic Foundry CLI lifecycle: `--no-prompt` discipline, run-from-app-root, scaffold order (Collections→Functions→Workflows→UI), validate-early, deploy-once/poll/release, multi-cloud ID-stripping, manifest/vite hands-off, Go-vs-Python, and the use-case frontmatter routing format.
- **Corrected** `foundry-functions-python.md` — real resource limits (timeout 30s default/900s max; req 124 KB / resp 120 KB; pkg 50 MB; 100 concurrent; Python 3.13); "functions as last resort"; no-secrets-manager + `APIIntegrations().execute_command_proxy()`; wrap-array-for-workflow.
- **Noted** in `logscale-ingest-via-functions.md` the `data` vs `payload` field delta (repo uses `request.body.get("data")`).
- Updated `building-foundry-apps-with-claude-code.md` and the foundry-platform index.

## Sources
`03-research/sources/2026-07-23-foundry-skills-repo.md` — the cloned repo (files actually read), plugin v1.3.0, and referenced sample apps for future deep-dives.

## Lessons captured
L-2026-07-23-012 (accurate function limits; supersedes the imprecise note in L-007) and L-013 (API integration + execute_command_proxy over raw HTTP in functions).

## State for next session
Build-side knowledge is now accurate and CLI-grounded. Candidate future work:
deep-dive `foundry-sample-logscale` / `foundry-sample-ngsiem-importer` for a real
end-to-end ingestion runbook to seed the precedent corpus.
