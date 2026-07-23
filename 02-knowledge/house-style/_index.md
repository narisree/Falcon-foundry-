# House style — index

Patterns that every runbook should follow. House style **overrides generic
docs**; when a past onboarding proved a better way, that pattern lives here and
wins. This folder starts nearly empty (no precedent corpus yet) and grows as we
complete real onboardings.

## Files

- `runbook-skeleton.md` — the standard structure every runbook follows.
- (grows: `ingestion-method-choice.md`, `parser-conventions.md`, `validation-queries.md`, etc.)

## Standing conventions (seeded)

1. **Lead with prerequisites & permissions.** Roles, API scopes, network paths before any "click here" step.
2. **Justify the ingestion method.** State why this method over the alternatives, with a source.
3. **Every concrete claim is cited or flagged.** Console paths, parser functions, endpoints, roles → citation or "inference."
4. **Always include a validation section** proving data both *arrives* and *parses*.
5. **Flag version-sensitive UI.** Any console path gets a "verify current path" note if the source is dated.
6. **Timestamps get explicit treatment** — format, timezone, precision — never assumed.
7. **CPS/ECS normalization is the target**, not ad-hoc field names, for detection use cases.

Promote a lesson here once it has recurred 2+ times (see `.claude/rules/self-improvement.md`).
