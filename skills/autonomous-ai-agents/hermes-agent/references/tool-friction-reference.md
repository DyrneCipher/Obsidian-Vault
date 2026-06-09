# Tool Friction Reference — 2026-06-20

## Memory Tool: Multiline REPLACE Failures

**Symptom**: `memory(action="replace")` fails with "No entry matched" when `old_text` contains backticks, pipes, or complex whitespace.

**Fix**: Use `remove` (match unique short substring) then `add` as two-step replace:
```
memory(action="remove", target="memory", old_text="SHORT UNIQUE SUB")
memory(action="add", target="memory", content="new entry")
```

## fact_store: Tag Parameter Errors

**Symptom**: `fact_store(action="add", tags=[...])` triggers numpy shape errors.

**Fix**: Omit tags or use simple strings. Facts are stored — tags are optional. Don't retry more than twice.

## skill_manage write_file: Correct Parameter

**CRITICAL**: The parameter is `file_content=` NOT `content=`. Using `content=` causes silent failure.

## Memory Capacity Strategy

- Hard cap: 2,200 chars across 5 entries
- When >80% full: consolidate before adding
- Never store code blocks or tables — store file paths only
- Compress: "INTJ/8w1/DOM73% Architect" not full sentences

## write_file: Silent Truncation

Files >5KB may truncate. Split large documents into sub-files under a directory.

## Terminal Tool: Pipe/Glob Blocking

Terminal blocks: pipes (`|`), globs (`*.md`), `cd &&`, long-running processes.
- Use `workdir` parameter for paths
- Use `search_files()` for file discovery
- Use `read_file()` for reading
- Use `write_file()` for writing

## Cron Job Model Field

`model: null` does NOT inherit gateway model. Always set explicitly: `"model": "openrouter/owl-alpha"`

## Git Is Local-Only (2026-06-19)

No remote configured. All commits local:
```bash
cd '/opt/data/Documents/Obsidian Vault'
git add -A
git commit -m "message"
# No push
```

*Updated: 2026-06-20*
