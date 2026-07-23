# Building Falcon Foundry Apps with Claude Code (foundry-skills plugin)

CrowdStrike ships an **open-source Claude Code plugin** — `CrowdStrike/foundry-skills`
— that teaches an AI coding assistant to scaffold, validate, and deploy Foundry
apps from a natural-language prompt via the Foundry CLI. This matters to us two
ways: (1) it's a concrete tool to *build* a custom-ingestion Foundry app, and
(2) it's a reference implementation of the **skill-file pattern** this very
knowledge base uses.

**Provenance:** CrowdStrike tech-hub "Build Falcon Foundry Apps with Claude Code"
(direct fetch 403-blocked → grounded in the official repo
`github.com/CrowdStrike/foundry-skills`, **cloned and read directly 2026-07-23**)
and the Claude plugin listing `claude.com/plugins/crowdstrike-falcon-foundry`.
Version-sensitive (plugin v1.3.0). **See `foundry-cli-app-lifecycle.md` for the
extracted CLI build workflow, and `03-research/sources/2026-07-23-foundry-skills-repo.md`.**

## Install

```
# Anthropic plugin marketplace
/plugin install crowdstrike-falcon-foundry

# Custom marketplace
/plugin marketplace add CrowdStrike/foundry-skills
/plugin install crowdstrike-falcon-foundry@foundry-marketplace

# Local dev
git clone https://github.com/CrowdStrike/foundry-skills.git
claude --plugin-dir /path/to/foundry-skills
# or permanently, in .claude/settings.json:  {"plugins": ["/path/to/foundry-skills"]}
```
Prompt → deployed app in ~5-10 minutes.

## The ten skills (hub-and-spoke)

| Skill | Purpose |
|---|---|
| `development-workflow` | **Orchestrator** — parses the prompt, runs Foundry CLI scaffolding, delegates to sub-skills |
| `api-integrations` | OpenAPI spec import, auth config, SOAR sharing |
| `functions-falcon-api` | Call Falcon APIs from functions (OAuth + SDKs) |
| `workflows-development` | YAML workflows with Fusion SOAR actions/triggers |
| `ui-development` | React/Vue UI pages (Shoelace components, Falcon theming) |
| `functions-development` | Scaffold Go/Python serverless functions with the CrowdStrike SDK |
| `collections-development` | JSON-Schema data models + CRUD |
| `security-patterns` | OAuth scoping, input validation, content security |
| `debugging-workflows` | Troubleshoot CLI/manifest/deploy issues |
| `e2e-testing` | End-to-end tests via `@crowdstrike/foundry-playwright` |

The orchestrator follows hub-and-spoke: every specialized skill routes back
through `development-workflow`.

## Repo layout (reference for skill structure)

```
foundry-skills/
├── .claude-plugin/        # plugin config
├── hooks/                 # router, guard, integration hooks
├── skills/                # one dir per skill, each with a SKILL.md
│   ├── development-workflow/ ... e2e-testing/
├── use-cases/             # *.md real-world patterns (frontmatter: skills, capabilities)
├── AGENTS.md  CLAUDE.md  GEMINI.md
├── plugin.json  marketplace.json  requirements.txt
```

## How the SKILL.md pattern works (the part to learn from)

- Each capability is a **`SKILL.md`** in its own directory. A skill file carries:
  purpose/scope, CLI command patterns & syntax, config examples, integration
  points with other skills, best-practice/security notes, and use-case pointers.
- **Use-case matching:** the orchestrator **globs `use-cases/*.md` and scans the
  frontmatter `description`** to match a user request to a known pattern; each
  use-case's frontmatter names the `skills` and `capabilities` it needs
  (`api-integration`, `workflow`, `function`, `collection`, `ui-page`,
  `ui-extension`). This is a clean model for description-driven skill selection.
- **Hooks enforce quality (advisory + guard):**
  1. **UserPromptSubmit hook** — detects Foundry action-verb + noun ("create a foundry app") and triggers skill routing.
  2. **PreToolUse advisory hook** — injects reminders to use the right skill when Foundry intent is detected, without restricting tool access.
  3. **CLI guard hook** — validates/auto-corrects Foundry CLI syntax (e.g. forces `--no-prompt` to avoid EOF failures; blocks manual dir creation that would produce an invalid `manifest.yml`).

## Foundry CLI commands the skills drive

```bash
foundry login
foundry apps create --name "My App" --no-prompt --no-git
foundry api-integrations create --name X --spec /tmp/spec.json --no-prompt
foundry ui pages create --name X --from-template React --no-prompt
foundry ui extensions create --name X --from-template React --sockets "activity.detections.details" --no-prompt
foundry functions create --name X --language python --no-prompt
foundry collections create --name X --schema /tmp/schema.json --no-prompt
foundry workflows create --name X --spec /tmp/workflow.yaml --no-prompt
foundry apps validate --no-prompt
foundry apps deploy --change-type Patch --change-log "msg" --no-prompt
foundry apps release
```
Note the consistent **`--no-prompt`** discipline (non-interactive; the guard hook enforces it).

## Example single prompt (from the docs)

> "Create a Falcon Foundry app with an Okta API integration (OpenAPI). Share its
> listusers endpoint with Fusion SOAR. Add an on-demand workflow to email/print
> the users. Add a UI extension that calls listusers and displays the results."

Exercises api-integrations + workflows + ui-development through the orchestrator.

## How we use this knowledge

- When a custom-source onboarding needs a **built app** (function-based LogScale
  ingest, a UI submit form, scheduled poll workflow), point the user to this
  plugin as the fastest authentic build path, and reference the specific
  sub-skill (e.g. `functions-development` + `collections-development` for a
  poll-and-checkpoint ingester).
- As a **design reference**, its description-driven use-case matching and
  guard/advisory hooks mirror this project's advisory-gates + skill approach.

## Lessons for our own agent
- Consider a `use-cases/` style index with frontmatter descriptions to route
  onboarding requests to the closest pattern (candidate improvement — see lessons).

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
