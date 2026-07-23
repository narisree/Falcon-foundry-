---
name: onboarding-lint
description: Quality checker for CrowdStrike Falcon Foundry / NG-SIEM custom log source onboarding runbooks. Runs as a Python script when available; falls back to a cognitive checklist when execution is blocked.
---

# onboarding-lint

This skill audits an onboarding runbook for source authenticity, completeness, sequencing, parsing/normalization correctness, and house-style adherence.

## Invocation

When a runbook is generated at `08-generated/<folder>/`:

1. Try: `python3 .claude/skills/onboarding-lint/lint.py 08-generated/<folder>/runbook.md`
2. If exit code 0: emit findings JSON. Done.
3. If blocked: fall through to the cognitive checklist.

When falling through: "Checker could not run; running cognitive review against the same rubric."

The Python checker is a **heuristic** aid — it can flag structural and citation-shape problems, but it cannot judge whether a cited page truly supports a claim. That judgment is yours (and the blind critic's).

## Cognitive checklist

### Severity 1 — Errors (the runbook will fail if executed)
- **E.NOSAMPLE** — A parser/normalization step is given but no representative log sample or format was ever established. Parsing guidance without a known format is a guess.
- **E.WRONGXPORT** — The ingestion method contradicts the source's actual transport (e.g. "point the HEC token at it" for a device that can only emit UDP syslog).
- **E.MISSINGPREREQ** — A step depends on a connector, role, token, or network path that no earlier step establishes.
- **E.MECHMISMATCH** — The Foundry ingestion mechanism doesn't match the data type. Streaming/custom **events** → `FoundryLogScale.ingest_data` / `APIHarnessV2 IngestDataV1` (scope `app-logs:write`, repo `foundry_{app_id}_applicationrepo`). Periodically-refreshed **reference/lookup data** → `NGSIEM().upload_file(lookup_file=, repository=)` (scope `humio-auth-proxy:write`). Using one where the other is required is an error. (Refs: `reference-sample-apps.md`.)

### Severity 2 — Source authenticity (the cardinal check)
- **C.UNCITED** — A concrete, specific claim (console path, connector/parser name, CLI flag, API endpoint, required role) has no citation and is not marked "inference."
- **C.FABRICATED** — A cited URL looks constructed/guessed rather than one that was actually retrieved during research. Cross-check against `03-research/sources/`.
- **C.NORESEARCH** — For a novel source (no precedent in `02-knowledge/onboarding-runbooks/`), there is no evidence that live research was performed. Research is mandatory for novel sources.

### Severity 2.5 — Semantic / normalization mismatches (reads fine, wrong downstream)
- **S.FIELDMAP** — A source field is mapped to an NG-SIEM / data-model field of a different meaning, scale, or type (e.g. an epoch-millis timestamp mapped to a field expecting ISO-8601, or a vendor severity scale mapped 1:1 without a transform).
- **S.TIMESTAMP** — Timestamp parsing ignores timezone, format, or precision differences.
- **S.SCOPEMATCH** — The declared manifest `auth.scopes` don't match the ingestion mechanism used: `app-logs:read/write` for LogScale event ingest; `humio-auth-proxy:write` for `NGSIEM().upload_file` lookup uploads. A scope/mechanism mismatch will fail at runtime.
- **S.ECSEMIT** — A function/lookup emits vendor-native field names instead of ECS/CPS names. Normalize at emit (JSON keys / CSV headers = ECS field names, e.g. `destination.ip`, `file.hash.sha1`), per CPS Module/Vendor guidelines.

### Severity 2.7 — Version / UI accuracy
- **F.STALEUI** — A console menu path or feature name is cited from a source old enough that the UI has likely changed, with no "verify current path" caveat.
- **F.NAMEDRIFT** — A product/feature name that CrowdStrike has since renamed (e.g. old vs. current NG-SIEM / LogScale / Foundry terminology) is used without noting the mapping.
- **F.WRONGLIMIT** — Cites a flat "15-minute function timeout" (the real default is 30 s, max 900 s) or the wrong local port (function local server is 8081; `foundry ui run` is 25678), or omits the 124 KB request / 120 KB response payload caps. (Ref: `foundry-cli-app-lifecycle.md`, `foundry-functions-python.md`.)

### Severity 3 — House-style deviations (works, but not our convention)
- **H.NOPREREQ** — Runbook doesn't lead with an explicit prerequisites & permissions section.
- **H.NOVALIDATION** — Runbook lacks a validation section showing how to confirm data is arriving AND parsing correctly.
- **H.NOWHY** — The ingestion-method choice isn't justified against alternatives.

### Severity 4 — Risks (no violation, but lab-test first)
- **R.LABTEST** — A parser or field mapping that is reasonable but unverified against a real sample; flag for lab testing.
- **R.PERMSCOPE** — Required API scope/role is inferred from analogy, not confirmed.

## Output format

```
## Lint findings

### Errors (E.*)
### Source authenticity (C.*)
### Semantic / normalization (S.*)
### Version / UI accuracy (F.*)
### House-style deviations (H.*)
### Risks (R.*)
### Looks correct
```

If no findings in a category, omit the heading.
