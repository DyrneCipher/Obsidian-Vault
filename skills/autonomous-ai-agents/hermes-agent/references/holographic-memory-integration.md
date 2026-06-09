# Holographic Memory Integration (2026-06-02)

## Config

Already active in `/opt/data/config.yaml`:
```yaml
memory:
  provider: holographic
  holographic:
    db_path: /opt/data/memory_store.db
    auto_extract: true
    default_trust: 0.5
    hrr_dim: 1024
```

Also enabled in plugins:
```yaml
plugins:
  enabled:
  - memory/holographic
```

## DB Schema

- `facts` — fact_id, content, category, tags, trust_score, retrieval_count, helpful_count, created_at, updated_at, hrr_vector (BLOB, 1024 × float32)
- `entities` — entity_id, name, entity_type, aliases
- `fact_entities` — fact_id → entity_id links
- `facts_fts` — FTS5 full-text index over content + tags
- `memory_banks` — bank_id, bank_name, vector (BLOB), dim, fact_count

## Encoding Facts

Use the Holographic plugin's `encode_fact` function. **Signature is `(content: str, entities: list[str], dim: int=1024)` — NOT `(content, category, tags)`.**

```python
import sys
sys.path.insert(0, '/opt/hermes/.venv/lib/python3.13/site-packages')
from plugins.memory.holographic.holographic import encode_text, encode_fact, similarity
import numpy as np

vector = encode_fact(content, entities=['tag1', 'tag2'], dim=1024)
blob = vector.astype(np.float32).tobytes()
```

Similarity scores in the 0.02-0.05 range represent meaningful matches for 1024-dim HRR vectors.

## Pitfalls

- **Zero vectors don't work.** Always use `encode_fact` or `encode_text`.
- **Entities must be a list of strings**, not a comma-separated string.
- **Fact deduplication is NOT automatic.** Check existence before inserting.
- **Auto-extraction uses an LLM** on every turn (memory extraction costs tokens, but minimal).
