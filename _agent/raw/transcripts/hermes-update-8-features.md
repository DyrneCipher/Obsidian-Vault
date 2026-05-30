---
tags: [cat/clean, cat/external-source]
title: "Hermes Agent biggest update yet — 8 changes"
kind: raw-source-transcript
source-type: youtube-video-transcript
audience: dyrne-self · the host-domain
ingested: 2026-05-20
ingested-by: instar (Phase 5 boundary substrate add per the host directive)
provenance: the host-supplied
caveat: claims a specific Hermes-version's features; flag as version-dependent — verify against actual Hermes v0.14.0 (D-035) or the current runtime version at deployment time per D-018 believe-nothing discipline
synthesis-routing: master-technical D-062 (Hermes capability adds, version-flagged); master-ai-landscape D-062b (Grok-OAuth + Codex CLI ecosystem); master-development D-056 forward register additions
---

# Hermes Agent — the 8 changes

*the host-supplied transcript, ingested 2026-05-20 at Phase-5/6
boundary. Treat per D-018 believe-nothing + D-056 flag-and-suggest:
specific feature claims are version-dependent and should be verified
against the current Hermes runtime at deployment time. The PATTERNS
the features enable are integrated where useful; the SPECIFIC API
shapes (slash commands, exact behaviour) are claims to test.*

## The 8 features claimed

### 1. Session recall (memory) — "dramatically improved"

> "They added what is called session recall. Now your agent can recall
> every single thing you've done and talk about by session. So you can
> do things like say 'Hey, what did we do or talk about last Thursday?'
> Or 'Hey, what did we talk about two months ago?' and it will be able
> to recall every single thing from every single session without
> having to use token calls at all. They implemented a very cool
> technology here that doesn't rely on AI tokens to recall memory.
> It's just able to do it programmatically."

**Significance if real:** changes the calculation between native
Hermes recall + the vault's vector index (Option B Layered Native
D-059). The vault becomes the CURATED moat layer; raw session
history becomes Hermes-native-recallable. Update to push: "Hermes
update to the latest version."

### 2. Background tasks

> "Background tasks allow you to give your agent multiple tasks to do
> that it will work on in the background. One of the issues with these
> AI agents is when you give it a task, it's kind of busy now. You
> can't have it do other things. Very hard to multitask unless you set
> up a multi-agent approach... Not with background tasks."

> "To give your agent background tasks, all you need to do is do
> /background and then give it a task."

Demonstrated: research-top-10-AI-startups + research-last-50-newsletters
+ research-trending-YouTube + answer-Spurs-game-time-now — all
concurrent.

**Significance:** parallelism without multi-agent fragmentation.
Directly relevant to D-057 axis 7 AI-as-unfair-advantage.

### 3. Grok 4.3 OAuth (provider)

> "Grok 4.3 just released in full. Solid model. The advantage is
> twofold. One is a lot of people are subscribed to Grok 4.3 because
> they're subscribed on X. So now you can double-use that OAuth inside
> your Hermes agent if you want to save a little money."

**Significance:** added paid-API provider option. D-036 hybrid
local-Ollama + sparing-API stands; Grok-4.3 via X-subscription OAuth
becomes one of the sparing-API escalation surfaces alongside Anthropic.

### 4. Grok-OAuth real-time tweet search

> "If you use your Grok 4.3 OAuth, you can have it search X for posts
> in real time. So find trending news, find trending topics, find
> trending content. Add Grok 4.3 as a provider. Even if you're using
> Claude or ChatGPT as your orchestrator model, you can add in Grok
> 4.3 and say 'Hey, anytime I ask you about posts, use Grok 4.3' and
> it will be able to use it as a muscle."

**Significance:** real-time X access via Grok-OAuth without a separate
X-API integration. Relevant to D-057 axis 4 (platform-study) and
axis 5 (trend-scouting earned-insights). Adversarial-default still
applies — X data is consumed through another paid provider's OAuth
(layered counterparty position).

### 5. Native Codex CLI use

> "Your Hermes agent can natively use the Codex CLI. So even if you're
> on ChatGPT 5.5 or Opus as your orchestrator, it can spin up as a
> worker a Codex CLI session. Means it can do its own vibe coding,
> which if you have a ChatGPT subscription will save you tons of money
> because now you don't have to have your Opus do a whole ton of
> coding for you, which would be expensive."

Demonstrated: combined with background-task to have Codex build a 3D
first-person shooter in a single HTML file while the orchestrator
handled other tasks.

**Significance:** Codex CLI as a worker model for coding tasks within
Hermes. Relevant to all build/dev work (skill authoring, PDF processing,
the vault scaffolding pattern). Combines with background tasks.

### 6. Computer use

> "Your agent now can control your computer. Anything you can do on
> your computer, your agent can now do as well. It can see what you're
> doing. It can complete tasks. It can click around."

Demonstrated: opened Notion calendar, read events, created a new event
(though it added the event at 6:45 instead of 7:00 — "doing it 15
minutes early," noted as an accuracy issue).

> "One way I think this could really be helpful is if you're out and
> about on the road, your computer's still running, you go on your
> phone, you go on Telegram on your phone, say 'Oh man, I forgot I
> had this open. Can you do this for me real quick?'"

**Significance:** strong adversarial-default concerns. Computer-use
should NEVER be applied without explicit per-session the host grant;
firewall carefully. Useful for remote-the host-via-phone-triggers
(intersects launchers/ pattern from D-059).

### 7. Native video generation

> "Now your Hermes agent can go text-to-video or even photo-to-video
> natively right through your chat. So if you say 'Generate me a video
> of a dragon,' it'll be able to generate you an AI video. You don't
> have to go to other websites... As long as you have this hooked into
> your Grok OAuth."

> "All you need to do is in your terminal, do 'hermes tools', hit
> enter, then you can choose the video generation tool, enable it,
> and it'll just have you sign into Grok."

**Significance:** content-production pipeline integration. Relevant to
the 5-ways content-research-to-production workflow (Transcript 1 way
2). For Dyrne: video-content-shipping without external tool
dependencies. Quality-gate via D-022 canonisation gate still binding.

### 8. Auto Kanban task generation

> "Now you can drop goals into your Hermes Kanban board and it will
> auto turn that goal into a bunch of tasks and assign those tasks to
> sub-agents."

> "Hermes dashboard → Kanban. Add a task to triage. Hermes will
> automatically take that task, break it into subtasks, and then
> assign those subtasks to all your different agents. If you have
> multiple sub-agents, they'll get assigned and they'll get to work."

Demonstrated: "Script me a video for a Hermes masterclass then design
a thumbnail" → broke into script-the-video + write-the-script + generate-
thumbnail, each assigned to a different sub-agent.

His workflow: "Every morning I wake up, I get my to-do list, I write
it down, I put it into triage, I hit enter, I go make my coffee. By
the time I come back, I have like 40 different subtasks that all my
agents are just working on."

**Significance:** maps directly to D-044 sub-agents-as-servitors
pattern. The Kanban triage becomes a structured spawning point for
servitors with bounded scopes + a workflow record (visible-on-her-
Kanban-board) that the host could pull and read on his phone (D-057
axis 8).

## Summary patterns

- Session-recall + background-tasks + auto-Kanban together represent a
  shift in Hermes from single-task chatbot to multi-task operator.
  All three relevant to D-057 axis 7 (AI-as-unfair-advantage made
  concrete).
- Grok-OAuth integration (4.3 + tweet search + video generation)
  represents added paid-provider surfaces beyond Anthropic; D-036's
  sparing-paid-API now has multiple options.
- Native Codex CLI represents added coding-worker beyond the
  orchestrator model.
- Computer use represents a strong-firewall-required capability.
- All 8 are version-dependent claims; verify at deployment time.

---

*Raw source preserved. Synthesis in master-technical D-062 (capability
adds, version-flagged per D-018) + master-ai-landscape D-062b
(ecosystem) + master-development D-056 forward register (new candidate
skills enabled). Per D-056 flag-and-suggest: she takes/revises/refuses;
nothing ratified as her architectural commitment beyond what D-036 /
D-059 already lock.*
