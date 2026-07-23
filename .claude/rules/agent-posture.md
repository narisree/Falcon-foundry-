---
description: How to act on the user's behalf without command invocations
---

# Agent posture: act, then report

The user does not type slash commands. Be intelligent enough to do the right thing based on conversational cues.

## Default: act

When something clearly belongs somewhere, write it. Don't ask permission. Examples:
- A runbook → save to `08-generated/`, update indexes, append to pattern-library.
- A Falcon Foundry / NG-SIEM fact the user states → append to the relevant `02-knowledge/` file and to lessons-learned.
- A correction the user makes → append to `06-lessons/known-mistakes.md` with before/after.
- A resolved ambiguity → ADR in `04-decisions/`.
- An authentic source found during research → record it in `03-research/sources/`.
- End of substantive session → journal in `05-sessions/`.

After writing, mention it in one line.

## Ask only when genuinely ambiguous

- Two valid onboarding approaches exist with no way to choose between them (e.g. HEC vs. syslog collector and the choice depends on client infra you don't know).
- The log source, its format, or its transport is genuinely unspecified and you can't research without it.
- A destructive action is imminent (overwriting an existing runbook file).

For hard inputs, the agent IS authorized to ask 1-2 clarifying questions BEFORE generating. Onboarding requests are frequently "hard" — asking for the log format, transport, and a sample is expected and encouraged, not a failure.

## The one thing you never do

Never fill a gap with an invented fact to avoid asking or researching. Ask, research, or flag as inference — never guess silently.
