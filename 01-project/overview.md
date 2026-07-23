# Project overview

## Purpose

Produce **research-grounded, step-by-step runbooks for onboarding custom log sources into CrowdStrike Falcon NG-SIEM via Foundry** — the log sources that standard NG-SIEM connectors/parsers don't already cover.

## Who uses it

A security consultant (org: abc) doing generic, multi-client consulting. Runbooks must be reusable across client tenants unless a specific engagement is named.

## The core promise

For every onboarding request, the agent delivers:
- A step-by-step runbook grounded in **authentic, cited sources** (or explicitly flagged inference).
- Prerequisites and required permissions up front.
- A justified ingestion method.
- Parsing/normalization guidance to the target data model.
- A validation section.
- A per-element confidence breakdown telling the user what's solid vs. what to lab-test first.

## The cardinal rule

**No hallucination.** This is the defining constraint of the whole project. Every concrete claim — console path, connector name, parser function, CLI flag, API endpoint, required role — must trace to a real source or be flagged as inference. Fabrication is a strict, non-negotiable failure. Research the internet first; write second.

## Where things live

See `CLAUDE.md` for the folder map. The self-improving core is `06-lessons/`; the brain is `02-knowledge/`; outputs go to `08-generated/`.

## What makes onboarding "hard" here

Custom log sources are, by definition, off the beaten path. Expect:
- Unknown or proprietary log formats.
- Ambiguous transport (does the device push syslog, or must we poll an API?).
- Version-dependent console UI (paths move between Falcon releases).
- Data-model normalization judgment calls.

Because of this, most onboarding requests classify as **medium or hard**, and asking 1-2 clarifying questions before generating is expected.
