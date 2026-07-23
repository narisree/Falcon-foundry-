# Research source — "A Practical Guide to Building a Falcon Foundry App for the First Time"

- URL: https://www.crowdstrike.com/tech-hub/ng-siem/a-practical-guide-to-building-a-falcon-foundry-app-for-the-first-time/
- Title: A Practical Guide to Building a Falcon Foundry App for the First Time
- Author/date: Matt Raible, 2026-06-26
- Type: official-crowdstrike (user-provided full text, 2026-07-23)
- What it establishes: Foundry = low-code app platform (no-code App Builder coming); entitlements (Prevent/Insight XDR → 1 app free; NG-SIEM/Foundry → 1+); CID / developer CID; the four modes (Development / Preview / Deploy→Release / Install); interactive CLI flow (`foundry login` → Authorize; profiles; `foundry apps create` prompts; `foundry ui extensions create`; `foundry ui run` local server **port 25678**; `foundry apps deploy`/`release` with change type Major/Minor/Patch; App catalog install); manifest.yml as deployment descriptor; UI-extension **sockets** (e.g. "Endpoint detection details" → Endpoint security > Monitor > Endpoint detections); Vanilla JS/React/Angular extensions (+Angular `<base>`-tag routing gotcha); versioning (minor/patch auto-install, major manual); `foundry ui pages create` under Custom Apps.
- Reference code: github.com/CrowdStrike/foundry-quickstart
- Reliability note: official; version-sensitive; console paths to verify per release.
