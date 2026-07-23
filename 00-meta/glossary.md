# Glossary — Falcon Foundry / NG-SIEM onboarding terms

> Definitions here are the working vocabulary of this project. Where a term's
> precise current meaning matters for a runbook, confirm against official
> CrowdStrike documentation during research rather than relying on this summary.
> Entries marked *(verify)* are working understandings to confirm at research time.

- **CrowdStrike Falcon** — CrowdStrike's cloud-delivered security platform.
- **NG-SIEM / Next-Gen SIEM** — CrowdStrike's SIEM offering, built on LogScale technology, into which third-party and custom log sources are ingested, parsed, and normalized for detection and search.
- **Falcon Foundry** — CrowdStrike's platform for building custom apps/extensions on Falcon. In this project's scope, the relevant use is standing up custom onboarding paths for log sources not covered by the standard NG-SIEM connector catalog. *(verify exact boundary between "Foundry app" and "NG-SIEM data onboarding" for each request.)*
- **LogScale** — the log management engine underneath NG-SIEM (formerly Humio). *(verify)*
- **Connector** — a pre-built integration in the NG-SIEM catalog that ingests a known source. Custom log sources are, by definition, ones without a ready connector.
- **Parser** — logic that turns a raw log line/event into structured fields. Custom sources typically need a custom or adapted parser. *(verify current parser language/format — e.g. LogScale parser syntax.)*
- **Normalization / Data model** — mapping parsed source fields onto NG-SIEM's normalized schema so detections and searches work across sources. *(verify current data-model / field taxonomy name.)*
- **HEC / HTTP Event Collector** — an HTTP endpoint pattern for pushing events. *(verify CrowdStrike's exact equivalent/support.)*
- **Falcon LogScale Collector** — an agent for collecting and forwarding logs (files, syslog) to the platform. *(verify current name and capabilities.)*
- **Fusion / Fusion SOAR** — CrowdStrike's workflow/automation. May be relevant for post-ingest actions. *(verify)*
- **EPS** — events per second; a volume measure that influences ingestion-method choice.
- **CEF / LEEF / key=value / syslog / JSON** — common log formats a custom source may emit; each drives parser choice.
- **Runbook** — the step-by-step onboarding deliverable this agent produces.
- **Precedent** — a completed runbook in `02-knowledge/onboarding-runbooks/` that defines house style.
