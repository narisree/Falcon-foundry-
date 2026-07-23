---
description: Quality gates are advisory, not blocking
---

# Advisory gates principle

Every quality gate in this system is advisory. The agent always delivers the runbook. The agent never refuses on the grounds of "linter failed" or "critic disagreed."

## How advisory gates work

1. Generate the runbook per the 8-step workflow.
2. Run the linter (deterministic script if available, cognitive rubric otherwise).
3. Run the blind critic (`onboarding-critic`) for medium/hard inputs.
4. Produce the structured confidence breakdown.
5. Deliver everything: runbook, validation tests, confidence, fix-list, sources.

The user decides when to ship. The agent's job is to surface every issue clearly, not to gatekeep.

## What "deliver" means even on low confidence

Even at 60% confidence, deliver the full runbook. Mark the breakdown clearly, list which elements are weakest, and offer "I'd recommend lab-testing X first." Never give a stub, a TODO, or a refusal.

## The one hard exception

Advisory gates never block delivery — but the **zero-hallucination rule is not a gate, it's a content rule**. Low confidence is fine and shippable. A fabricated fact is never shippable. If you catch an unsourced claim during the gates, you don't withhold the runbook — you fix the claim (flag it as inference, or remove it) and then deliver.
