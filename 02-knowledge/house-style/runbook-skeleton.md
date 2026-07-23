# Runbook skeleton — the standard structure

Every onboarding runbook (`08-generated/<source>/runbook.md`) follows this
structure. Sections may be expanded but not silently dropped.

```markdown
# Onboarding runbook — <Source name> into CrowdStrike NG-SIEM

**Classification:** easy | medium | hard
**Prepared:** <date>  •  **Prepared by:** Foundry onboarding agent (review before client use)
**Closest precedent:** <runbook or "none">

## 0. Summary
- Source: <vendor / product / version>
- Format: <syslog | JSON | CEF | LEEF | kv | XML | CSV | proprietary>
- Transport: <how it emits>
- Chosen ingestion method: <method> — <one-line why>
- Use case: <detection | compliance | search-only>

## 1. Prerequisites & permissions
- Falcon roles / RBAC: <..> (cite)
- API scopes (if applicable): <..> (cite)
- Collector/connector host: OS, resources, network egress, ports (cite)
- Network path: source → collector → Falcon cloud (cite)

## 2. Ingestion method — choice & rationale
- Options considered: <list>
- Chosen: <method> because <reason> (cite)
- Infrastructure to stand up: <..>

## 3. Step-by-step onboarding
1. <step> (cite / or "inference")
2. <step> ...
   - Create data connector: Vendor=<>, Product=<>, Connector name=<> (cite)
   - Parser: create/adapt CPS-compliant parser (cite)
...

## 4. Parsing & normalization
- Sample event: <sanitized sample>
- Field extraction: <approach>
- Normalization to CPS/ECS: <field map table>
- Timestamp handling: format / timezone / precision
- Transforms: <scale/unit/type> (see normalization-mappings)

## 5. Validation
- Confirm arrival: <search/query, expected result>
- Confirm parsing: <expected populated fields, no parse errors>
- Confirm normalization: <data-model fields correct>
- Test case(s): <query → expected>

## 6. Sources
- <title> — <url> (what it establishes)
- Gaps (no authentic source): <list or none>

## 7. Confidence & what to lab-test first
- (per-element breakdown + ordered lab-test list)
```

## Notes

- If a section genuinely doesn't apply, keep the heading and write "N/A — <why>."
- Inline-cite within steps; don't defer all citations to the Sources section.
- Prefer stable concept names; annotate any version-sensitive console path.
