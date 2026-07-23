# Publishing Certified Apps on Falcon Foundry

Lifecycle knowledge: how a completed Foundry app (e.g. a custom-ingestion app) is
published to the app catalog for distribution across clouds. Useful when a
consulting deliverable is a reusable app rather than a one-tenant setup.

**Provenance:** CrowdStrike tech-hub "Publishing Certified Apps on Falcon
Foundry" (Matt Raible, 2026-02-10), full text provided by user 2026-07-23.
Version-sensitive; verify console paths.

## What certified apps are

Foundry apps reviewed/approved by CrowdStrike for distribution via the app
catalog. Benefits: GitHub-visible review workflow, automatic updates for end
users, cross-cloud availability (**US-1, US-2, EU-1, Gov-1**), and a "Certified"
badge. Supports all Foundry artifact types **except RTR scripts** (functions,
workflows, UI extensions, collections, Falcon LogScale repositories).

## Prerequisites (four)

1. **Certified app creator access** — not on by default; request via a CrowdStrike Support Portal ticket (feature flag enabled per tenant).
2. **GitHub account with verified email** — Foundry creates a *private* repo on your behalf for review (visible only to you + Foundry approvers).
3. **A working app that's deployed, released, and installed** in your tenant (gating requirement).
4. **Good documentation**, and no secrets/data files in the app (especially if open-sourcing).

## Developer profile

**Foundry > Developer profile**: enter organization name (shown in catalog),
authorize GitHub access, verify email. All three complete → ready to publish.

## Publication workflow

App must be installed first. **Foundry > App manager** → select app → **Publish
latest release** → **Publish**. Optional **open source** toggle makes the GitHub
repo public (code visible; app still only installable via catalog once granted).

Behind the scenes: Foundry creates a private repo (first publication) and opens a
PR with the app contents in the **CrowdStrike-Foundry** org for review.

Status states: **Pending Review → Review in Progress → Approved → Publishing →
Successful**. If reviewers "request changes," fix the app and repeat
deploy/release/install/publish; changes appear in the same PR.

## Review focus

Primarily **security**: code vulnerabilities, appropriate API permissions,
customer risk. Functionality gets a high-level review only.

## After approval

Appears with a "Certified" badge. **Access is not automatic** — CrowdStrike
controls visibility: enable for a few test CIDs first, then individual CIDs or all
CIDs. Recommendation: test on a non-owner CID before broad rollout.

## Updates & versioning

Each new release → new publication (new PR in the same repo). Approved versions
are immutable. Release versions (app manager) differ from publish versions
(global). Minor/patch updates auto-apply; major updates show "Update Available"
and require user acceptance.

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
