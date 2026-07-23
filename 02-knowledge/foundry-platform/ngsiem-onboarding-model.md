# NG-SIEM custom log source onboarding — the model

**Provenance:** Grounded in official CrowdStrike Developer Center material
(developer.crowdstrike.com/ngsiem and .../ngsiem/cps/overview) retrieved via
web search on 2026-07-23. Direct page fetch was blocked (HTTP 403 bot
protection), so **UI-exact wording and current menu paths must be re-verified
in the Falcon console or the live docs before relying on them in a client
engagement.** Concepts below are corroborated across multiple official and
secondary sources; exact labels may drift by release.

## The core idea

CrowdStrike Next-Gen SIEM (NG-SIEM) lets you ingest and normalize **any** log
source. For common sources there's a library of **third-party connectors**
where parsing and field mapping are done for you. For sources **without** a
ready connector — this project's whole subject — you provide the **parser and
mappings** yourself. *(official: developer.crowdstrike.com/ngsiem)*

## The data flow

Source data → CrowdStrike cloud → **parser** (extracts, populates, and
normalizes fields) → NG-SIEM repository for third-party data → data is
queryable / aggregatable / correlatable alongside native Falcon telemetry.
*(official: developer.crowdstrike.com/ngsiem)*

## Creating a data connector (concept-level)

When adding a new connector you:
1. Select a **Vendor** and **Product**.
2. Enter a **Connector name**.
3. In the **Parser details** section, choose an existing parser or **create a new parser**.

*(reported from official Developer Center content; verify exact console labels in-tenant.)*

## The CrowdStrike Parsing Standard (CPS)

Custom parsers must follow the **CrowdStrike Parsing Standard (CPS)**, which:
- Normalizes extracted fields to the **Elastic Common Schema (ECS)**, with
  **documented deviations**.
- Uses standardized values defined by **Module Guidelines** and **Vendor
  Guidelines**.

*(official: developer.crowdstrike.com/ngsiem/cps/overview — retrieved via search;
verify the current CPS version and the exact required-field list against the
live CPS docs, which were not directly fetchable here.)*

## Parser starting points

CrowdStrike provides a **Parser Template** with downloadable working examples.
Examples reported: **AWS CloudTrail, AWS RDS MySQL, AWS WAF, Zscaler Deception**.
These are useful precedents for how a compliant parser is structured.
*(official Developer Center; verify the current example set.)*

## What this means for a runbook

For a custom source with no connector, the onboarding spine is typically:
1. Get the source's logs to the CrowdStrike cloud (choose an ingestion method).
2. Create a data connector (Vendor / Product / Connector name).
3. Create/adapt a **CPS-compliant parser** that normalizes to ECS + CPS.
4. Confirm the parsed, normalized data lands in the NG-SIEM repository and is searchable.

## Open items to verify per engagement (do not assume)

- The **current** ingestion methods and their exact names (e.g. HEC/HTTP push, Falcon LogScale Collector, CrowdStream/Cribl, API/S3) — confirm which the source supports.
- The **current CPS version** and full required-field list.
- **Exact console navigation** for adding a connector and a parser in the client's Falcon release.
- Which **data model / normalization taxonomy** the client expects for their detection use cases.

## Cited sources (see 03-research/sources/2026-07-23-ngsiem-onboarding.md)

- https://developer.crowdstrike.com/ngsiem/ — NG-SIEM data onboarding, connectors, parsers, data flow.
- https://developer.crowdstrike.com/ngsiem/cps/overview/ — CrowdStrike Parsing Standard (ECS mapping, Module/Vendor Guidelines).
- https://developer.crowdstrike.com/accomplish/stream-and-analyze-data/ — streaming & analyzing data.
