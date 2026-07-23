# Foundry Log Source Onboarding Agent

A persistent, self-improving Claude Code knowledge base + agent that produces **research-grounded, step-by-step runbooks for onboarding custom log sources into CrowdStrike Falcon NG-SIEM via Foundry** — specifically the log sources that standard NG-SIEM connectors don't yet cover.

## What it does

When you give it a log source name (and the details it asks for), it:

1. Classifies the request (easy / medium / hard).
2. **Researches the internet first** for authentic, real articles, official docs, blogs, and forum threads — no invented steps or UI paths.
3. Consults past runbooks for house style.
4. Produces a step-by-step onboarding runbook with prerequisites, permissions, ingestion method, parsing/normalization guidance, and validation steps.
5. Runs advisory quality gates (linter + blind critic + structured per-element confidence).
6. Tells you, per element, what is rock-solid vs. what to test in a lab first.
7. Learns from every correction you make.

## Hard rule

**No hallucination.** Every step traces to an authentic source (official CrowdStrike docs, a real blog/guide, a forum thread) or a precedent runbook, or it is explicitly flagged as inference with reduced confidence. Fabricated CLI flags, connector names, UI paths, or parser syntax are a strict no.

## How to use it

Just talk to it. Start a session and it loads its rules, knowledge, and lessons automatically. Then say something like:

> "I need to onboard <log source name> into NG-SIEM. It's not in the connector catalog."

It will ask the details it needs (log format, transport, sample logs, target NG-SIEM data model, etc.), research, and deliver the runbook.

## Layout

See `CLAUDE.md` for the full folder map. Key folders:

- `01-project/` — the workflow, confidence framework, feedback loop.
- `02-knowledge/` — Foundry/NG-SIEM platform reference, onboarding standards, past runbooks, house style.
- `06-lessons/` — the self-improving core.
- `08-generated/` — every runbook it produces.
