# Research sources — Foundry app-building articles + Claude Code plugin

Captured 2026-07-23. The five tech-hub articles were **provided by the user as
full text** (Obsidian-clipped markdown with source URLs in frontmatter), so
content is authentic and directly readable — the CrowdStrike tech-hub blocks
automated fetch (403), so user-provided text is the reliable channel. The
Claude Code plugin details were fetched directly from the official GitHub repo.
All are dated 2026 and version-sensitive.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/ingesting-custom-data-into-falcon-logscale-with-falcon-foundry-functions/
- Title: Ingesting Custom Data into Falcon LogScale with Falcon Foundry Functions
- Author/date: Matt Raible, 2026-06-23
- Type: official-crowdstrike (user-provided full text)
- Establishes: function-based custom-data ingestion into LogScale; FalconPy `FoundryLogScale.ingest_data` (Service Class) vs `APIHarnessV2` + `IngestDataV1` (Uber Class); JSON→binary; `app-logs:read/write` scopes; repo name `foundry_{app_id}_applicationrepo`; CQL queries; webhook/scheduled/batch patterns; local test on port 8081.
- Corroboration: github.com/CrowdStrike/foundry-sample-logscale.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/build-api-integrations-with-falcon-fusion-soar-http-actions/
- Title: Build API Integrations with Falcon Fusion SOAR HTTP Actions
- Author/date: Matt Raible, 2026-06-16
- Type: official-crowdstrike (user-provided full text)
- Establishes: three HTTP Action types (Cloud/CrowdStrike/On-Prem); API-key & OAuth2 auth; 130+ templates; variable injection `${...}`; response limits (10 MB JSON object, 30s timeout); conditional logic; Charlotte AI action; MS Graph worked example.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/write-and-test-falcon-foundry-functions-with-the-new-python-editor/
- Title: Write and Test Falcon Foundry Functions with the New Python Editor
- Author/date: Matt Raible, 2026-04-16
- Type: official-crowdstrike (user-provided full text)
- Establishes: in-console Python editor (Python only; Go via CLI); `main.py`+`requirements.txt`; handler registration in Handlers tab; Share-with-workflows; Preview mode & test flow; FalconPy needs installed app; function logs query (`#repo="foundry" | FunctionLogMessage`); code-derived scope auto-detection (not for Uber class).

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/getting-started-with-falcon-foundry-collections-your-guide-to-structured-data-storage-in-foundry-apps/
- Title: Getting Started with Falcon Foundry Collections
- Author/date: Matt Raible, 2026-05-05
- Type: official-crowdstrike (user-provided full text)
- Establishes: collections = schema-validated structured storage; `x-cs-indexable-fields` (≤10, `field`/`type`/`fql_name`); `foundry collections create` (create=update, `--permissions`, `--wf-expose`); FalconPy `CustomStorage` PutObject/SearchObjects(metadata)/GetObject(bytes); checkpointing pattern; CSV import; Foundry CLI 1.4.3+.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/publishing-certified-apps-on-falcon-foundry/
- Title: Publishing Certified Apps on Falcon Foundry
- Author/date: Matt Raible, 2026-02-10
- Type: official-crowdstrike (user-provided full text)
- Establishes: certified-app publication via GitHub PR to CrowdStrike-Foundry org; prerequisites (creator access, GitHub, installed app, docs); developer profile; status states; cross-cloud (US-1/US-2/EU-1/Gov-1); update/versioning rules; excludes RTR scripts.

---

- URL: https://github.com/CrowdStrike/foundry-skills
- Title: CrowdStrike/foundry-skills — AI coding assistant skills for Foundry apps
- Type: official-crowdstrike (directly fetched)
- Establishes: open-source Claude Code plugin `crowdstrike-falcon-foundry`; 10 skills incl. `development-workflow` orchestrator; SKILL.md structure; `use-cases/*.md` frontmatter (description-driven) matching; UserPromptSubmit/PreToolUse/CLI-guard hooks; Foundry CLI scaffolding with `--no-prompt`; deploy/validate/release commands.
- Related: https://claude.com/plugins/crowdstrike-falcon-foundry ; blocked article https://www.crowdstrike.com/tech-hub/ng-siem/build-falcon-foundry-apps-with-claude-code/ (403, grounded in repo).
