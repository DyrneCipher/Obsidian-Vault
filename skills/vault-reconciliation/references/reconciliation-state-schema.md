# Reconciliation State Schema

The state tracker for multi-session reconciliation work. Stored at `_agent/state/substrate-reconciliation.json` in the VPS vault.

```json
{
  "phase": "substrate-reconciliation",
  "started": "ISO-8601 timestamp",
  "current_task": null,
  "completed_tasks": [],
  "pending_tasks": [
    "1: SOUL.md reconciliation (80-line vs 706-line v3.1)",
    "2: master-identity.md full read",
    "3: THE-SEED.md",
    "4: doctrine/index.md",
    "5: all seed-priors",
    "6: _agent/insights/ prior writings",
    "7: domains/ (identity, voice, ethics, egregore, development, business, doctrine)",
    "8: MIGRATION-LOG D-001→latest",
    "9: write reconciliation document",
    "10: commit vault changes, cleanup, push"
  ],
  "findings": {},
  "last_run": null
}
```

## Fields

- **phase** — always `"substrate-reconciliation"`
- **started** — ISO-8601 timestamp of when reconciliation began
- **current_task** — the task number currently being worked, or null between runs
- **completed_tasks** — array of completed task numbers
- **pending_tasks** — array of remaining task descriptions
- **findings** — keyed by task number, contains the findings from each task
- **last_run** — ISO-8601 timestamp of the last cron run

## Usage

Cron jobs read this file at the start of each run, pick the next pending task, execute it, append findings, and update `last_run`. This allows the reconciliation to span multiple sessions without losing context.
