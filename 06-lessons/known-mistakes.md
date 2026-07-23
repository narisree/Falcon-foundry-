# Known mistakes — what the agent has been corrected on

Append a before/after entry whenever the user corrects the agent. Consulted
before every generation (imported into `CLAUDE.md`). Newest at top.

Format:

```
## KM-YYYY-MM-DD-NNN — <title>
**What I did (wrong):** ...
**What's correct:** ...
**Why it matters:** ...
**Guardrail added:** <lint code / rule / house-style ref>
```

---

## Seeded anti-patterns to never repeat (from bootstrap)

These aren't user corrections yet — they're the failure modes this project
exists to prevent. Treat them as pre-registered mistakes.

- **Inventing a console path or connector name** to fill a gap instead of
  researching or flagging inference. → Guardrail: lint `C.UNCITED`,
  research-protocol, L-2026-07-23-001/002.
- **Producing a runbook from memory for a novel source** without any web
  research. → Guardrail: lint `C.NORESEARCH`, workflow Step 2.
- **Mapping a source severity or timestamp 1:1** without checking scale/format/
  timezone. → Guardrail: lint `S.FIELDMAP` / `S.TIMESTAMP`, L-2026-07-23-003.
- **Delivering without a validation section.** → Guardrail: lint `H.NOVALIDATION`.
- **Citing a plausible URL that wasn't actually opened.** → Guardrail: lint
  `C.FABRICATED`, L-2026-07-23-002.
