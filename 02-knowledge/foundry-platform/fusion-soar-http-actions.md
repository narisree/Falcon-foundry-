# Falcon Fusion SOAR HTTP Actions — no-code API integration

**Relevance to onboarding:** for an **API-based source or enrichment** where you
don't need a custom app, HTTP Actions call any REST API directly from a Fusion
SOAR workflow — a faster alternative to a Foundry Function for the fetch step.
Pair with a scheduled trigger to poll an API, or with the LogScale-ingest
function to land results.

**Provenance:** CrowdStrike tech-hub "Build API Integrations with Falcon Fusion
SOAR HTTP Actions" (Matt Raible, 2026-06-16), full text provided by user
2026-07-23. Prerequisites: Falcon Fusion SOAR + Falcon Next-Gen SIEM.
Version-sensitive; verify console specifics.

## When to use HTTP Actions vs a Foundry app

- **HTTP Action** — straightforward REST calls, auth via API key / OAuth2 / CrowdStrike context, conditional logic. ~10 minutes to configure. Covers the vast majority of API integration needs.
- **Foundry app / Function** — only when you need a custom UI or serverless functions (e.g. heavy transform, LogScale ingest of a custom schema).
- If the target API has an **HTTP Action template** (130+ vendor APIs, parsed from OpenAPI specs), that's the fastest path — it pre-fills URL/method/headers/auth/body; you just add credentials. Templates cover a single call, not a whole workflow, and don't store secrets.

## Three HTTP Action types

| Type | Use case | Auth | Network |
|---|---|---|---|
| **Cloud HTTP Request** | External internet APIs (Slack, PagerDuty, MS Graph, VirusTotal) | API Key, Basic, OAuth 2.0 | Public internet from Falcon platform |
| **CrowdStrike HTTP Request** | Falcon APIs | Tenant context (automatic) or API key | CrowdStrike endpoints |
| **On-Premises HTTP Request** | Internal APIs behind firewalls | API Key, Basic, OAuth | Internal network via **static host group** |

- **CrowdStrike HTTP Request** is free to all Fusion SOAR users; many endpoints auto-authenticate from tenant context. For specific scopes, create an API client (**Support and resources > API clients and keys**) and map the endpoint's doc section header to the required scope (e.g. `/devices/combined/devices/v1` → `hosts` section → `hosts:read`).
- **On-Premises**: static host groups only (no dynamic), best practice ≤20 hosts, optional proxy + custom-cert trust.

## Authentication patterns

- **API key** — header name + value (e.g. `Authorization: Bearer <key>`, or `X-API-Key: <key>`). Configure once, reuse; keys stored securely, not logged. Edit/delete via the pencil/trash icons when `Use existing` is selected.
- **OAuth 2.0 (client credentials)** — token URL + client ID + client secret; Fusion SOAR auto-refreshes tokens. Example (Microsoft Graph):
  - Token URL: `https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token`
  - Scope: `https://graph.microsoft.com/.default`
  - Grant type: `Client Credentials`

## Request configuration

- **Variable injection**: `${variable_name}` in URL/body/query; variables prompt at execution time (replace with test values when testing). Trigger inputs auto-become variables in later steps.
- **Body**: JSON, plain text, CSV, or none.
- **Headers tab** for custom headers (auth headers configured separately).
- **Query tab** for params (handles encoding) — e.g. OData `$select`, `$filter`, `$top` for MS Graph.

## Response handling

- Response = headers + body; **max 10 MB, must be a JSON object (not array)**.
- Reference outputs: `${activity_name.HTTP.response_status_code}`, `${activity_name.HTTP.body.<path>}`.
- **Generate schema** from a test response (recommended) so later steps validate.
- **Timeout: 30 seconds max** per request — optimize with `$select`/pagination.

## Workflow-building blocks demonstrated

- **On-Demand trigger** with a JSON input schema (typed, validated fields).
- **Conditional branching** on `Response Status Code` (e.g. 200 vs 404).
- **Charlotte AI — LLM Completion** action (model e.g. "Claude Latest", low temperature 0.1) to summarize/transform a response; can be constrained to a JSON schema for clean output.
- **Send email** actions with `${...}` variable references; supports HTML and CEL-style data transforms (`cs.json.decode(...)`).

## Troubleshooting (from the article)
- Variables not resolving → names are case-sensitive and must be set upstream.
- Schema mismatch → re-run **Test** and **Generate schema**.
- OAuth 401 → check tenant/client id/secret, scopes, admin consent.
- 30s timeout → `$select`, pagination, check endpoint responsiveness.

## Verify per engagement
- Whether a template exists for the target vendor API.
- Current scope-mapping for CrowdStrike HTTP Requests.
- On-prem host-group + certificate/proxy specifics.

Official docs referenced: Fusion SOAR HTTP Actions (`docs.crowdstrike.com/r/u981b536`), CEL/data-transform reference (`docs.crowdstrike.com/r/k223d842`).

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
