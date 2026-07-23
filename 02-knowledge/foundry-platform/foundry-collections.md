# Falcon Foundry Collections — structured data storage

**Relevance to onboarding:** Collections give a Foundry app/function persistent,
schema-validated storage. For **poll-based ingestion** they're the idiomatic way
to hold **checkpoints** (last-processed timestamp) so a scheduled function
doesn't re-ingest or miss events. Also used for config, feature flags, reference
/ lookup data.

**Provenance:** CrowdStrike tech-hub "Getting Started with Falcon Foundry
Collections" (Matt Raible, 2026-05-05), full text provided by user 2026-07-23;
corroborated by FalconPy `CustomStorage` docs. Prereq in article: Foundry CLI
**1.4.3+**. Version-sensitive.

## What they are

Structured data stores integrated with Foundry: **schema validation**,
**FQL-based querying**, **role-based access control**. Persist across workflow
executions, function calls, and user sessions.

## Schema (JSON Schema + CrowdStrike extension)

- Standard draft-07 JSON Schema: `type`, `properties`, `required`, validation (`minimum`/`maximum`, `format`, `enum`, `default`, `items`).
- CrowdStrike extension **`x-cs-indexable-fields`** designates efficiently
  queryable fields — up to **10** — each with:
  - `field` (JSON pointer, e.g. `/userId`), `type`, `fql_name` (name used in FQL).
```json
{
  "$schema": "https://json-schema.org/draft-07/schema",
  "x-cs-indexable-fields": [
    { "field": "/userId", "type": "string", "fql_name": "user_id" }
  ],
  "type": "object",
  "properties": { "userId": { "type": "string" } },
  "required": ["userId"]
}
```

## CLI

```bash
foundry collections create --name user_preferences \
  --schema schemas/user_preferences.json --description "Store user preferences"
# same command with an existing name UPDATES it (no separate edit command)
foundry collections create --name secure_data --schema ... --permissions "data-access-permission"
foundry collections create --name events_csv --schema ... --wf-expose true   # expose to workflows
```
Run from inside a Foundry app directory (`foundry apps create` first).

## CRUD from a Function — FalconPy `CustomStorage`

```python
from falconpy import CustomStorage
custom_storage = CustomStorage(ext_headers=_app_headers())  # X-CS-APP-ID for local test

# Store
custom_storage.PutObject(body=json_data, collection_name="event_logs", object_key=event_id)
# Query (returns METADATA, not full objects)
custom_storage.SearchObjects(filter=f"event_id:'{event_id}'", collection_name="event_logs", limit=5)
# Fetch full object (returns bytes → json.loads(...decode('utf-8')))
custom_storage.GetObject(collection_name="event_logs", object_key=event_id)
```
- `SearchObjects` supports `filter` (FQL), `sort` (e.g. `last_processed_timestamp.desc`), `limit`. It returns metadata only — use `GetObject` for values.
- Deployed functions get context auth automatically; `ext_headers` (`X-CS-APP-ID`) is only for local run/test.
- Always check `response["status_code"]` (400 = schema validation fail, 404 = object not found).

## Checkpointing pattern (for incremental / poll ingestion)

```python
# read latest checkpoint
resp = custom_storage.SearchObjects(filter=f"workflow_id:'{wid}'",
        collection_name="processing_checkpoints", sort="last_processed_timestamp.desc", limit=1)
# ... GetObject for the value, fetch events since last_processed_timestamp ...
# write new checkpoint
custom_storage.PutObject(body={"workflow_id": wid, "last_processed_timestamp": now, "status": "completed"},
        collection_name="processing_checkpoints", object_key=f"checkpoint_{wid}")
```
This makes poll-based ingestion resilient and non-duplicating — pair with the
LogScale-ingest function and the 15-min execution limit / pagination guidance.

## Other capabilities (from the article)
- Direct/programmatic access via the Falcon API with proper auth/headers.
- CSV → collection import (parse CSV, transform to schema, `PutObject` per row); uses `pandas` in the sample.
- Query from UI extensions via `foundry-js`.

## Verify per engagement
- Current Foundry CLI version + `collections` flags.
- Indexable-field cap (10) and FQL naming in the client's release.

## Cited sources — see `03-research/sources/2026-07-23-foundry-app-articles.md`
