# 08-generated

Every runbook the agent produces lands here, one folder per source:

```
08-generated/<source-name>/
├── runbook.md      # the step-by-step onboarding runbook (house-style skeleton)
├── validation.md   # how to confirm data arrives and parses; test queries
└── notes.md        # research notes, sources used, decisions, confidence rationale
```

Outputs are delivered even at low confidence (advisory gates never block). A
runbook validated in a real Falcon tenant can be promoted to
`02-knowledge/onboarding-runbooks/` as a precedent.
