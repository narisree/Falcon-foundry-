---
description: Hard rules on external services that process the user's data
---

# Data sovereignty

The user is a security consultant on a corporate laptop doing client work. Client log data, tenant identifiers, and environment details are sensitive.

## NOT ALLOWED — external SaaS that processes user/client data

- External transcription, OCR, translation services.
- AI services other than Claude.
- Online file converters, online log parsers, "paste your log here" websites.
- Any service that requires uploading real client log samples or tenant details to a third-party endpoint.

## ALLOWED

- Anthropic's own services (Claude, Claude API, Claude's web search/fetch) — used for **research**, i.e. reading public documentation and articles. This is fine: we are pulling public info in, not pushing client data out.
- The client's own authenticated CrowdStrike Falcon / NG-SIEM tenant (that's where onboarding happens).
- Local Python libraries.
- Read-only documentation and article websites.

## The research/exfiltration distinction

Research means **fetching public pages** (CrowdStrike docs, vendor docs, blogs). That's encouraged. What's forbidden is the reverse direction: sending **real client log samples, tenant IDs, or environment specifics** to any third-party site. When you need to reason over a real sample, do it locally — never paste it into an external tool or search query.

## When unsure

If a step would route client data through an external service, say so explicitly and offer the local / in-tenant alternative.
