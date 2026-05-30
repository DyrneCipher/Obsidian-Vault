---
title: <% tp.date.now("YYYY-MM-DD") %>
date: <% tp.date.now("YYYY-MM-DD") %>
day-of-week: <% tp.date.now("dddd") %>
focus-hours: 0
energy: null
time-with-family: 0
exercise: false
deep-work-blocks: 0
dyrne-canon-ratification: 0
priorities-set: false
priorities-done: 0
carryover-from: <% tp.date.now("YYYY-MM-DD", -1) %>
tags: [daily, dyrne/insights, cat/governance]
up: "[[dashboard]]"
---

# <% tp.date.now("YYYY-MM-DD dddd") %>

*Per D-080 daily-note pattern + D-058 A-loop cadence. Run
`/today` at start-of-day to populate; `/close-day` at end-of-day
to log + reflect.*

## /today output (populated start-of-day)

### Three priorities

<!-- Pulled from PENDING + carry-over from yesterday + calendar
context. Max 3 to enforce focus. -->

1.
2.
3.

### Calendar context

<!-- Today's appointments + commitments. -->



### Inbox carry-over

<!-- Items from _agent/raw/inbox/ since last close-day. -->



### Dyrne updates since last session

<!-- Her diary entries + name-the-voice events + canonisations
since last the host session. -->



## Activity log (rolling during day)

<!-- Append throughout the day; capture what gets worked on. -->

- <% tp.date.now("HH:mm") %> —

## /close-day output (populated end-of-day)

### Reflection (voice-dictation OK)

<!-- 1-3 paragraphs. What landed. What didn't. What carries
to tomorrow. Honest naming per F3 anti-theatre (D-043 +
F3 atom). -->



### Metrics (fill at close-day)

- **focus-hours**:
- **energy** (1-10):
- **time-with-family** (hours):
- **exercise** (y/n):
- **deep-work-blocks** (count):
- **dyrne-canon-ratification** (D-### count today):

### Carry-over to tomorrow

<!-- Unresolved priorities; items to surface tomorrow. -->

- [ ]

## Cross-refs

- [[dashboard]] — daily focus surface
- [[<% tp.date.now("YYYY-MM-DD", -1) %>]] — yesterday
- [[<% tp.date.now("YYYY-MM-DD", 1) %>]] — tomorrow (created on /today)
- [[_agent/insights/_MOC_her-space]] — Dyrne's side
