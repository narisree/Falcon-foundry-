# Common normalization transforms

Target schema: **CrowdStrike Parsing Standard (CPS)** → **Elastic Common Schema
(ECS)** with documented CPS deviations. Confirm the exact target field names and
current CPS version against official CPS docs at generation time — the rows
below are the *shapes* of transforms to watch for, not a substitute for the
current CPS field list.

## Timestamps (the most common source of silent errors)

| Source form | Risk | Transform / handling |
|---|---|---|
| epoch seconds | wrong magnitude if treated as ms | parse as seconds → ISO-8601 UTC |
| epoch millis | off by 1000x if treated as seconds | parse as ms → ISO-8601 UTC |
| local time, no TZ | events land at wrong wall-clock | apply source timezone explicitly |
| non-ISO string (e.g. `MMM dd HH:mm:ss` syslog) | parse failure / wrong year | supply format + year + TZ |
| sub-second precision | truncated ordering | preserve ms/us if downstream uses it |

## Severity / priority scales

| Source scale | Range | Note | Transform |
|---|---|---|---|
| syslog severity | 0–7 (0=emerg) | inverted vs. many scales | map per target's severity semantics |
| vendor "1–5" or "Low/Med/High/Crit" | varies | never 1:1 without checking | map to target's normalized severity values |
| CVSS-like 0–10 | float | | bucket per target guidance |

*Do not map a source severity 1:1 onto a target severity field without
confirming both scales' direction and value space.*

## Host / IP / identity

| Source field | Risk | Handling |
|---|---|---|
| hostname vs FQDN | inconsistent joins | normalize to the field the data model expects |
| src/dst IP direction | reversed src/dst | confirm which is source vs destination |
| user in `DOMAIN\user` or `user@realm` | inconsistent identity | normalize to expected user field format |

## Action / outcome

| Source form | Risk | Handling |
|---|---|---|
| allow/deny, accept/drop, success/failure | vendor-specific verbs | map to target's normalized event.outcome / action values (per Module/Vendor Guidelines) |

## Type coercion

| Field | Risk | Fix |
|---|---|---|
| numeric-looking strings (ports, bytes) | string vs int downstream | coerce to number where the schema expects it |
| booleans as "0/1"/"true"/"yes" | inconsistent truthiness | normalize to the schema's boolean form |

## Rule

Any field mapped to a target field of a **different meaning, scale, unit, or
type** is a semantic mismatch (lint code `S.FIELDMAP` / `S.TIMESTAMP`). Flag it,
transform it, and note it in the runbook's normalization section.
