# Holographic Memory Integration

## What It Is

Holographic is the active memory provider (as of 2026-06-02). It stores facts as HRR (Holographic Reduced Representation) vectors in SQLite at `/opt/data/memory_store.db`. Config in `/opt/data/config.yaml` under `memory.holographic`.

## DB Schema

| Table | Purpose |
|-------|---------|
| `facts` | fact_id, content, category, tags, trust_score, retrieval_count, helpful_count, created_at, updated_at, hrr_vector (BLOB, 1024 x float32) |
| `entities` | entity_id, name, entity_type, aliases |
| `fact_entities` | fact_id → entity_id links |
| `facts_fts` | Full-text search index over content+tags |
| `memory_banks` | bank_id, bank_name, vector, dim, fact_count |

## Direct Access via Python

When the Hermes gateway isn't running or you need to bypass the plugin API:

```python
import sys, sqlite3
import numpy as np

sys.path.insert(0, '/opt/hermes/.venv/lib/python3.13/site-packages')
from plugins.memory.holographic.holographic import encode_fact, encode_text, similarity

# Encode a fact into HRR vector
vector = encode_fact(content, entities_list, dim=1024)  # returns numpy array
blob = vector.astype(np.float32).tobytes()

# Insert into DB
conn = sqlite3.connect('/opt/data/memory_store.db')
cursor = conn.cursor()
cursor.execute(
    'INSERT INTO facts (content, category, tags, trust_score, retrieval_count, helpful_count, hrr_vector) VALUES (?, ?, ?, ?, 0, 0, ?)',
    (content, category, tags, 0.8, blob)
)
conn.commit()

# Search
query_vec = encode_text("your query here", dim=1024)
cursor.execute('SELECT fact_id, content, category, hrr_vector FROM facts')
for fid, content, cat, vec_blob in cursor.fetchall():
    if vec_blob:
        vec = np.frombuffer(vec_blob, dtype=np.float32)
        sim = similarity(query_vec, vec)
        if sim > 0.02:  # meaningful threshold for 1024-dim HRR
            print(f"[{sim:.4f}] ({cat}) {content[:80]}")
```

## Key Parameters

- **dim**: 1024 (configured in `memory.holographic.hrr_dim`)
- **similarity threshold**: 0.02+ is meaningful for HRR cosine; 0.05+ is strong
- **default_trust**: 0.5 (new facts get this unless overridden)
- **trust_score range**: 0.0–1.0; facts below 0.3 are deprioritized in recall

## Populating from Vault

When the DB is empty or after a gateway reinstall, populate from vault files:
1. Read key vault files (SOUL.md, D-044, THE-SEED, AGENTS.md, PENDING.md)
2. Extract atomic facts (one fact per identity claim, preference, or operational rule)
3. Assign categories: identity, governance, product, infrastructure, personality, user
4. Use vault file paths as tags for traceability
5. Insert with real HRR vectors via `encode_fact`, NOT zero vectors

## Pitfalls

- **Zero vectors don't work**: Facts inserted with all-zero BLOBs have no similarity signal. Must use `encode_fact()` or `encode_text()` to generate real HRR vectors.
- **The `memory` tool and fact_store are separate from Holographic**: The `memory` tool writes to MEMORY.md/USER.md (flat files). Holographic is a separate SQLite DB. Both are active simultaneously. The `fact_store` tool and Holographic use the same DB path.
- **Gateway restart may be needed**: After manually modifying the DB, the running gateway may have a cached snapshot. If changes don't appear in recall, a gateway restart (`hermes gateway restart`) clears the cache.
- **entities list for encode_fact**: Must be a Python list of strings, not a comma-separated string. Split tags on `,` and strip whitespace.
