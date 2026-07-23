# Normalization mappings — index

Transformation tables for mapping source log fields onto the NG-SIEM normalized
schema (CrowdStrike Parsing Standard → Elastic Common Schema, with CPS
deviations). Every field a runbook maps must be checked for
scale/unit/value-space/type compatibility.

## Files

- `common-transforms.md` — recurring transforms (timestamps, severity scales, IP/host, action/outcome).
- (grows per source family as real mappings accumulate.)

## When you encounter a new mapping

1. Add a row to the relevant table in `common-transforms.md` (or a new file).
2. Capture it as a lesson if it was non-obvious.
3. Update the lint rubric / script if it should be caught automatically.
