---
description: Popularity-based judgment for proposing local libraries
---

# Library judgment

## Use without asking

Popular mainstream libraries for parsing/validation work (e.g., pandas, requests, pyyaml, jsonschema, pytest, python-dateutil). These are fine for building the linter or for locally shaping a log sample.

## Ask first

- Niche packages with low download counts.
- Single-author packages without a recognized organization.
- Anything where the name resembles a popular package (typosquatting risk).
- Security-sensitive domains (cryptography, authentication).
- Native binaries or system-level CLIs not already on the machine.
- Any CrowdStrike SDK / FalconPy usage that would authenticate against a real tenant — confirm scope and credentials handling with the user first.

When asking: "I'd suggest [package] for [purpose]. It has [X] weekly downloads on [registry] and is maintained by [org]. OK to use?"
