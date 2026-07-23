# Research source — CrowdStrike/foundry-skills repo (cloned)

Cloned 2026-07-23 to scratchpad (`--depth 1`) and read directly. The clone is
ephemeral (scratchpad); durable knowledge was extracted into
`02-knowledge/foundry-platform/`. The repo can also be installed as a Claude Code
plugin (`/plugin install crowdstrike-falcon-foundry`).

---

- URL: https://github.com/CrowdStrike/foundry-skills
- Title: CrowdStrike/foundry-skills — AI coding assistant skills for Falcon Foundry apps
- Publisher: CrowdStrike (official, MIT license)
- Plugin: `crowdstrike-falcon-foundry` v1.3.0 (`.claude-plugin/plugin.json`)
- Date accessed: 2026-07-23 (cloned)
- Type: official-crowdstrike (primary source, directly read)
- What it establishes (files actually read):
  - `skills/development-workflow/SKILL.md` — orchestrator: `--no-prompt` discipline, run-from-app-root rule, scaffold order (Collections→Functions→Workflows→UI), validate-early, deploy-once/poll-`list-deployments`, release-once, multi-cloud ID-stripping, manifest/vite hands-off rules, sub-skill delegation table, use-case globbing.
  - `skills/functions-development/SKILL.md` — resource limits (req 124 KB, resp 120 KB, timeout 30s/900s, mem 256MB/1GB, pkg 50MB, 100 concurrent), Python 3.13 runtime, "functions as last resort", no-secrets-manager, `APIIntegrations().execute_command_proxy()`, wrap-array-for-workflow, Go vs Python (Go no PATCH/no UI editor), requirements.txt pinning (leave `crowdstrike-falconpy` unpinned).
  - `use-cases/logscale-ingestion.md` — canonical custom-data→LogScale pattern (uses `request.body.get("data")`; `FoundryLogScale.ingest_data`; `APIHarnessV2`/`IngestDataV1`; `app-logs` scopes; `foundry_{app_id}_applicationrepo`; foundry-js query; batch/scheduled gotchas).
  - `use-cases/README.md` — use-case frontmatter format + orchestrator description-matching.
- Structure: `skills/` (10 skills, each `SKILL.md` [+ `references/`]), `use-cases/` (15 pattern files incl. logscale-ingestion, http-actions, api-pagination, detection-enrichment, publishing-certified-apps, python-functions), `hooks/` (`foundry-cli-guard.sh`, `foundry-skill-router.sh`, `foundry-session-start.sh`, `superpowers-foundry-bridge.sh`, `hooks.json`), `.claude-plugin/` (plugin.json, marketplace.json).
- Reliability note: official primary source, directly read. Version-sensitive (v1.3.0, 2026-06); confirm CLI flags via `foundry <cmd> --help` per release.
- Referenced sample apps (for future deep-dives): foundry-sample-logscale, foundry-sample-functions-python, foundry-sample-ngsiem-importer, foundry-sample-anomali-threatstream, foundry-sample-zscaler-internet-access.
