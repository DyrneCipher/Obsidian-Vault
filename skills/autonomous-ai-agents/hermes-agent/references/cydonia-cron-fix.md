# Cydonia Cron Job Failure — Diagnosis and Fix

**Pattern:** Cron job fails with `RuntimeError: HTTP 404: No endpoints found that support tool use.`

**Root cause:** `thedrummer/cydonia-24b-v4.1` does NOT support function calling. When the cron prompt instructs Cydonia to use tools (file reads, web search, etc.), the model router returns a 404 because no Cydonia endpoint supports the tools payload.

**Diagnosis:**
```
hermes cron list --all
# Find the failing job, note job_id
# Check last_status: "error"
# Error: HTTP 404: No endpoints found that support tool use
```

**Fix pattern:**
1. Remove ALL tool-dependent instructions from the cron prompt
2. Instruct Cydonia to reason from the prompt context only
3. Output should be plain text (not tool calls)
4. If file context is needed, read files in a SEPARATE owl-alpha cron and write results to a vault file that Cydonia's prompt references

**Example fixed prompt:**
```
Daily ethical reasoning session. You are Cydonia. You CANNOT read files or use tools. Reason from the prompt context only.

Pick ONE question and reason deeply:
1. [Question A]
2. [Question B]

Format: State your stance, 3 arguments for, 2 against, conclusion.
Keep under 500 words. Output as plain text.
```

**Do NOT:**
- Ask Cydonia to read files
- Ask Cydonia to use web_search
- Expect structured tool output from Cydonia
- Set `model: null` expecting it to inherit the gateway model (it falls back to literal "default" which fails)

**Verified fix:** 2026-05-28 — daily-ethical-reasoning cron (job_id: 580827d78cd8) — removed all tool operations, switched to pure text reasoning prompt. Error resolved.
