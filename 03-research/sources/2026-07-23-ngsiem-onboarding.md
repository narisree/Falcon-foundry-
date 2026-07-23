# Research sources — NG-SIEM custom log source onboarding (bootstrap)

Captured during agent bootstrap, 2026-07-23. Retrieved via web search; the
official pages returned HTTP 403 to direct automated fetch (bot protection),
so content below is from search-result summaries of those official pages and
should be re-verified in a browser / authenticated docs session before use in
a client engagement.

---

- URL: https://developer.crowdstrike.com/ngsiem/
- Title: Falcon Next-Gen SIEM | CrowdStrike Developer Center
- Publisher: CrowdStrike (official)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: NG-SIEM ingests/normalizes any log source; connector library for common sources; for others you provide parser + mappings; connector creation uses Vendor/Product/Connector name + Parser details; data flow source→cloud→parser→NG-SIEM repository→search.
- Reliability note: official, but summary-only (direct fetch 403) — verify UI wording in-tenant.

---

- URL: https://developer.crowdstrike.com/ngsiem/cps/overview/
- Title: CrowdStrike Parsing Standard | CrowdStrike Developer Center
- Publisher: CrowdStrike (official)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: Custom parsers must follow the CrowdStrike Parsing Standard (CPS); CPS maps fields to Elastic Common Schema (ECS) with documented deviations; standardized values via Module Guidelines and Vendor Guidelines.
- Reliability note: official, summary-only (direct fetch 403) — verify current CPS version and required-field list against live docs.

---

- URL: https://developer.crowdstrike.com/accomplish/stream-and-analyze-data/
- Title: Stream & Analyze Data | CrowdStrike Developer Center
- Publisher: CrowdStrike (official)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: streaming and analyzing ingested data in NG-SIEM.
- Reliability note: official; not directly fetched — listed for follow-up.

---

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/seamless-data-onboarding-with-crowdstrike-falcon-next-gen-siem-and-cribl-via-crowdstream/
- Title: Seamless Data onboarding with Falcon NG-SIEM and Cribl via CrowdStream
- Publisher: CrowdStrike (official tech hub)
- Date accessed: 2026-07-23
- Type: official-crowdstrike
- What it establishes: CrowdStream/Cribl as a data-onboarding path into NG-SIEM (relevant ingestion option).
- Reliability note: official; direct fetch 403 — verify details before citing specifics.

---

- URL: https://gappingersecurity.com/building-custom-parsers-for-crowdstrike-next-gen-siem/
- Title: Building Custom Parsers for CrowdStrike Next-Gen SIEM — GSRI
- Publisher: Gappinger Security (secondary blog)
- Date accessed: 2026-07-23
- Type: secondary-blog
- What it establishes: walkthrough of building custom parsers for NG-SIEM (secondary corroboration of the parser/CPS workflow).
- Reliability note: secondary; direct fetch 403 — corroborate against official CPS docs before relying on specifics.
