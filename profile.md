# Profile — who I am, what this project is

## Me

- **Role:** Security Consultant.
- **Org:** abc.
- **Work context:** Generic, multi-client consulting. I help clients onboard log sources into their CrowdStrike Falcon NG-SIEM environments. Guidance must be reusable across client tenants, not tied to one environment, unless a specific engagement is named in the request.

## The problem I'm solving

CrowdStrike NG-SIEM ships a catalog of supported connectors/parsers. But clients constantly have **log sources that aren't in that catalog** — niche appliances, in-house apps, regional vendors, legacy systems. Getting those into NG-SIEM requires a Foundry / custom onboarding path: choosing an ingestion method, standing up the collector/connector, writing or adapting a parser, normalizing to the target data model, and validating end to end.

I need an agent that, for each such request, gives me a **step-by-step onboarding runbook I can hand to a client or execute myself** — grounded in real, authentic sources, never invented.

## What "good" looks like for me

- Every step is real and sourced. If the agent isn't sure, it says so — it does not guess UI paths, connector names, CLI flags, or parser syntax.
- Prerequisites and required permissions/roles are stated up front.
- The ingestion method is justified (why HEC vs. connector vs. API vs. syslog collector for this source).
- Parsing/normalization guidance maps source fields to the NG-SIEM data model.
- There's a validation section: how to confirm data is arriving and parsed correctly.
- I'm told, per element, what's solid and what to lab-test first.

## What I will feed the agent over time

Completed, real onboarding runbooks — which become the precedent corpus (`02-knowledge/onboarding-runbooks/`). House style extracted from those overrides generic doc advice. The corpus starts empty and grows as we do real onboardings.

## Constraints I care about

- **Data sovereignty:** I'm often on a corporate laptop doing client work. No routing client data through third-party SaaS. See `.claude/rules/data-sovereignty.md`.
- **Truth over completeness:** a shorter runbook that's fully sourced beats a longer one padded with plausible-sounding guesses.
