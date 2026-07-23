# Research protocol — how to research before writing (mandatory)

This protocol operationalizes the cardinal rule: **research the internet for
authentic material before writing any runbook for a source you don't already
have a precedent for.** Skipping it is a known-mistake violation.

## When it's mandatory

- Any source with no close precedent in `02-knowledge/onboarding-runbooks/`.
- Any time a step would state a specific console path, connector name, parser
  function, CLI flag, API endpoint, or required role that isn't already
  confirmed in the knowledge base.

## The search plan

Run several targeted searches; don't stop at the first hit. Good query shapes:

1. `CrowdStrike NG-SIEM onboard "<source/vendor>" logs`
2. `CrowdStrike Falcon "<source>" parser` / `... connector`
3. `CrowdStrike LogScale ingest "<log format>"` (e.g. syslog, CEF, JSON)
4. `"<vendor product>" syslog format documentation` (for the source's own emission format)
5. `CrowdStrike Next-Gen SIEM custom log source data onboarding`

## Source ranking (what to trust)

1. **Official CrowdStrike** — product docs, Tech Center, official blog, release notes. Best for console steps, parser/connector specifics, permissions.
2. **The log source vendor's own docs** — best for the source's log format and how to make it emit.
3. **Reputable secondary** — established security blogs, recorded conference talks, official community/forum threads.
4. **Weak / avoid as sole basis** — undated content farms, unattributed forum posts, anything you can't corroborate. Never let a single weak source be the only basis for a concrete step.

## Verification discipline

- **Open the page.** Only cite URLs you actually fetched. A search snippet is a lead, not a citation.
- **Check the date.** CrowdStrike UI and feature names drift. Note the source's date; if old, flag version sensitivity ("verify current path").
- **Corroborate specifics.** For a critical concrete step (a permission, an exact endpoint), try to find a second source or an official one.
- **Watch terminology drift.** Humio→LogScale, and evolving NG-SIEM / Foundry naming. Map old terms to current ones.

## Recording sources

For every source you'll cite, add an entry under `03-research/sources/` (one file per source or a dated rollup) with:

```
- URL:
- Title:
- Publisher / author:
- Date (published / accessed):
- Type: official-crowdstrike | vendor-doc | secondary-blog | forum
- What it establishes: <the specific claim(s) it supports>
- Reliability note: <official / corroborated / single-weak-source>
```

The linter cross-checks cited URLs against this folder; a URL cited but not
recorded here gets flagged for "confirm it was actually retrieved."

## When research comes up empty

If, after a genuine search, you find no authentic source for a specific step:
- Mark that step **"Inference, not directly attested"** inline.
- Drop the **Source authenticity** confidence element accordingly.
- Add an entry to `07-questions/open-questions.md`.
- Never paper over the gap with an invented specific. A flagged gap is a good outcome; a confident fabrication is the worst outcome.
