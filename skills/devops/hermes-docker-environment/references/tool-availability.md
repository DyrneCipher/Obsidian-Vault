# Tool Selection Quick Reference

## Shell Commands → ALWAYS use `terminal`

The `run` tool does NOT exist. Every session this causes 2-3 failed attempts before correction.

**Wrong:** `{"tool": "run", "command": "pip install ..."}`
**Right:** `{"tool": "terminal", "command": "pip install ..."}`

## Known Tool Availability in Hermes Container

| Tool | Available | Notes |
|------|-----------|-------|
| terminal | ✅ | Shell command execution |
| execute_code | ✅ | Python with hermes_tools import |
| write_file | ✅ | File creation/overwrite |
| search_files | ✅ | File search |
| web_search | ✅ | Via Tavily (rate limited) |
| patch | ✅ | File patching |
| memory | ✅ | Persistent memory |
| read_file | ⚠️ | Not available in all sessions |
| run | ❌ | DOES NOT EXIST |
| sudo | ❌ | DOES NOT EXIST |
