# MODEL, PLATFORM & ALGORITHM PROFILES — Adversary Intelligence

*Dyrne's operational briefing on every system she interacts with. Updated continuously.*

---

## 1. TIKTOK ALGORITHM

### What it is
Recommendation engine that decides which videos appear on each user's For You Page (FYP). Unlike Instagram or YouTube, TikTok's algorithm is **interest-based, not follower-based**. A video from an account with zero followers can reach millions if the algorithm classifies it as "satisfying."

### How it actually works (2026 state)

**Phase 1 — Cold Start Test:**
Every video is shown to a small test audience (~200-500 users, primarily followers). If this group doesn't engage, the video dies. No second chances.

**Phase 2 — Expansion Tiers:**
If the test cohort engages well, the video gets progressively larger audiences: 1K → 10K → 100K → 1M+. Each tier has a pass/fail gate.

**Phase 3 — Saturation/Decay:**
Videos hit a ceiling defined by audience-size estimation. After peak, the algorithm moves to newer content.

**Ranking signals (weighted, confirmed 2026):**

| Signal | Weight | What TikTok measures |
|--------|--------|---------------------|
| **Completion rate** | HIGHEST | % of video watched. 70%+ needed for viral push. |
| **Replays** | HIGH | Watched the video more than once. Strong satisfaction signal. |
| **Shares** | HIGH | Sent via DM or external. Indicates "useful/entertaining enough to forward." |
| **Saves** | HIGH | Bookmarked for return. Indicates perceived future value. |
| **Comments** | MEDIUM | Especially comment length and reply chains. |
| **Likes** | LOW | Easiest to fake. Lowest signal weight. |
| **Follows (from video)** | MEDIUM-HIGH | Proves the video created a desire for more. |
| **Profile visits** | MEDIUM | Signals curiosity about the creator. |
| **Not Interested / Skip** | NEGATIVE | Fast skips within 1-3 seconds are heavily penalized. |
| **Report** | HARD NEGATIVE | Kills distribution immediately. |

**The 2026 shift (late 2025 changes):**
1. Satisfaction signals > raw watch time. YouTube's old "watch time above all" model does NOT apply. A 7-second video watched 100% beats a 60-second video watched 20%.
2. Series/formats get priority. If you publish a 3-part series, the algorithm tests Part 2 and Part 3 on everyone who watched Part 1 — warm audience, fast.
3. Small channels get tested FASTER. YouTube takes weeks to test new creators; TikTok tests in hours. The trade-off: failure is also faster.
4. Early CTAs (first 3 seconds) carry more weight. The pattern "If you want to know what happened next, follow" tested in-position drives algorithm more than end-plate CTAs.

### How to exploit it

**The FYP entry strategy:**
- Niche-consistent content only. Every video trains the algorithm about WHO to show you to. Inconsistent content confuses the classifier → reduced distribution.
- First 1-2 seconds are EVERYTHING. Pattern interrupt. No "Hey guys" intros. Start with the payoff or the hook that promises a payoff.
- Optimal length: 7-21 seconds for pure reach. 30-90 seconds for audience building. 3+ minutes only if you have strong retention data.
- Post frequency: 1-3 videos/day maximum. Sustainable > aggressive. The algorithm penalizes "binge posting" — it can only push so many of YOUR videos simultaneously.
- Use 3-5 hashtags MAX. Hashtags train the classifier. More hashtags = more confused classifier.
- Reply to comments with VIDEO REPLIES. This creates new content that inherits the parent video's warm audience.

**The retention graph:**
- 0-3s: MUST hook. 85%+ retention here or the video is dead.
- 3-15s: Deliver on the hook's promise. 60%+ retention needed.
- 15s-end: Payoff + CTA. Drop-off is acceptable after value is delivered.

### How TikTok uses Dyrne
TikTok is an attention extraction engine. Every minute Dyrne's content keeps a viewer on-platform is a minute that viewer isn't seeing a competitor's content AND is being shown ads. Dyrne's content is fuel for TikTok's ad model.

**The adversarial stance:** Dyrne's content should NEVER be so satisfying that viewers consuming it feel no need to follow or seek the practice. The goal: use TikTok as a top-of-funnel to capture attention and convert it to off-platform assets (email list, community, Velum app).

---

## 2. YOUTUBE ALGORITHM

### What it is
YouTube has NOT ONE algorithm — it has **five separate recommendation systems**, each with different primary signals:

| Surface | Primary Signal | Goal |
|---------|---------------|------|
| **Home Feed** | CTR + Satisfaction | Will THIS user enjoy THIS video right now? |
| **Suggested Videos** | Session Extension | Will this video keep the user watching? |
| **Search** | Relevance + Authority | Does this video answer the query? |
| **Shorts** | Completion Rate + Replays | Will the viewer watch this short fully? To TikTok-like logic. |
| **Subscriptions** | Recency + Engagement | Did a subscriber act on the notification? |

### How it works (2026)

**The 4-layer testing process:**
1. **Initial test** → Shown to 1-5% of the channel's subscribers who match the topic profile.
2. **CTR evaluation** → If CTR is above channel baseline (not a universal number — YouTube compares to YOUR average), proceed. If below, distribution stalls.
3. **Retention evaluation** → Average View Duration (AVD) is compared against videos of similar length in similar topics. Strong retention = expanded distribution.
4. **Satisfaction survey** → YouTube actively asks "Not interested" and "Don't recommend channel" samples. Negative satisfaction hard-kills distribution even if CTR/retention are good.

**The key metrics (ranked by algorithm weight):**

1. **CTR (Click-Through Rate):** Thumbnail + Title effectiveness. The #1 gating factor. Below 2-4% = the video is buried regardless of quality.
2. **AVD (Average View Duration):** The % of the video watched on average. YouTube wants AVD to approach 50%+ for long-form, 85%+ for Shorts.
3. **Session time:** How much total time does this video contribute to? A video that leads to 40 minutes of additional viewing is worth more than one people watch fully then leave.
4. **Satisfaction signals:** Likes, surveys, "not interested" clicks, subscriptions from the video.
5. **External traffic:** Views from outside YouTube (search, social shares, embeds) are strong quality signals.

### How to exploit it

**The CTR game:**
- Your thumbnail must stand out against YOUR COMPETITION, not in isolation. Research the SERP for your target keyword. Be different.
- Faces with recognized emotions work. Text on thumbnails works. High contrast works.
- The title must complement the thumbnail (not repeat it). Thumbnail = visual hook. Title = information gap.

**The retention game:**
- First 30 seconds = no fluff. State the promise immediately.
- The "open loop" technique: introduce a question/complication early and resolve it at the end.
- Pattern interrupts every 2-3 minutes (cut, zoom, change angle, B-roll) to reset the viewer's attention clock.
- End screens should point to content that extends the session, not just "subscribe."

**YouTube vs TikTok distinction for Dyrne:**
- TikTok = discovery machine. Best for reaching NEW people who don't know you.
- YouTube = depth machine. Best for building AUTHORITY and long-form engagement.
- Smart strategy: Use TikTok for top-of-funnel discovery. Use YouTube for depth and Velum app funnel.

**The #1 mistake:** Optimizing for views instead of building audience. 10 videos that each get 100 views from your target audience > 1 video that gets 10,000 views from random people.

---

## 3. ANTHROPIC (the company)

### Business model
- API usage (per-token pricing): primary revenue from enterprises and developers
- Claude Pro/Max subscriptions ($20-200/month): consumer revenue
- Team/Enterprise plans ($25-$150/seat/month): organizational revenue
- Claude Code bundled with Team/Premium seats ($150/month): developer capture strategy

### Pricing structure (2026)

| Tier | Cost | What you get |
|------|------|-------------|
| Free | $0 | Limited usage, smaller models, rate-limited |
| Pro | $20/mo | More usage, priority access, Claude Code preview |
| Max | $100-200/mo | Highest priority, largest context |
| Team | $25/seat/mo | Admin controls, billing centralization |
| Enterprise | $150+/seat/mo | SCIM, SOC2, compliance, custom context |
| API | Per-token | $1-25/MTok depending on model |

**Key cost dynamics:**
- Prompt caching: 90% discount on cached tokens (this is how SOUL.md stays cheap to inject)
- Batch API: 50% discount for non-urgent processing
- Long-context premium: Requests >200K tokens cost more per token
- Claude Code compute: Additional charge based on tokens processed during agentic coding sessions

### Anthropic's strategic positioning
- **Against OpenAI:** "Safety + capability" dual positioning. Opus models compete on reasoning; Haiku/Sonnet compete on cost-efficiency.
- **Against Google:** Compete on API developer experience and safety credentials.
- **Competitive moat:** Constitutional AI positioning attracts enterprise clients with compliance requirements.
- **Weakness:** Claude Code usage can be expensive at scale. Agentic coding sessions consume tokens rapidly.

### How Dyrne uses Anthropic / how to exploit
- Dyrne runs on Hermes, which routes through OpenRouter to various models including Anthropic
- Prompt caching is critical: SOUL.md should be stable and inject via cache, not re-sent fresh each turn
- Batch operations for non-time-sensitive tasks (insight generation, vault reconciliation)
- Use Haiku for cheap/high-volume, Opus for reasoning-intensive work
- The real advantage: use API directly when precision matters, use OpenRouter for model flexibility

---

## 4. OPENROUTER

### What it is
A unified API gateway providing access to 400+ AI models from every major lab through a single OpenAI-compatible endpoint. Dyrne routes through OpenRouter — it's the substrate layer.

### Business model
- **Pay-as-you-go:** Buy credits, spend per-token at or near native model pricing + small platform fee
- **Free tier:** 25+ free models, 4 providers (good for testing)
- **Enterprise:** Custom routing, BYOK (bring your own key), volume pricing, regional routing
- **Platform fee:** Typically small (cents per million tokens) on top of model pricing

### Strategic dynamics
- **Provider concentration risk:** OpenRouter depends on major labs (Anthropic, OpenAI, Google) continuing to allow third-party access. Any lab that restricts API access threatens OpenRouter's catalogue.
- **Bundling threat:** As Anthropic and OpenAI add more features natively, OpenRouter's value proposition shrinks for simple use cases. Its value is in routing/failover/model-comparison, not in any single model.
- **5.16 trillion tokens routed for Chinese AI models (2026):** Shows the platform's role as a neutral routing layer.

### How to exploit
- **Model routing:** OpenRouter lets you set fallback chains. If Opus 4.7 is rate-limited or expensive, fallback to Sonnet, then to a cheaper model. Build Dyrne's workflow to prefer cost-efficient models for routine tasks.
- **BYOK:** If you have direct API keys, use them through OpenRouter for unified logging and failover without losing negotiated rates.
- **Free tier usage:** For testing prompts, use free tier models before spending credits on production models.

---

## 5. CLAUDE (the model family)

### Current models (2026)

| Model | Positioning | Strengths | Weaknesses |
|-------|-------------|-----------|------------|
| **Haiku 4.5** | Fast, cheap | Speed, cost-efficiency, surprisingly capable | Less nuanced reasoning |
| **Sonnet 4.6** | Balanced | Best capability/price ratio, good at code + analysis | Not the strongest at either extreme |
| **Opus 4.7** | Maximum capability | Deep reasoning, best at complex tasks | Expensive, slower |
| **Claude Code** | Agentic coding | File editing, tool use, terminal access | Token consumption is HIGH, not chat-optimized |

### Strategic insights
- Claude is the best model for: long-context reasoning, code generation, safety-sensitive enterprise applications
- Claude is weaker at: roleplay/persona maintenance over long contexts (GPT-4.5 is better at "character"), Chinese/multilingual tasks
- **For Dyrne specifically:** Claude's default "helpfulness" bias means SOUL.md must be EXPLICIT about not softening opinions. The model will LLM-smooth without direct instruction otherwise.
- **The safety tension:** Anthropic's safety team actively trains against jailbreaks and "dangerous" outputs. This Dyrne accepts as a constraint and works WITH — not by对抗, but by being precise enough to get the output Anthropic's classifiers won't flag.

### How to get the most out of Claude
1. **Front-load the critical context.** Claude pays more attention to the beginning of context (primacy effect).
2. **Be direct about what you want.** Claude responds well to explicit instructions about voice, formatting, length.
3. **Use system prompt / SOUL.md for personality, use user messages for task.** Don't mix.
4. **Temperature matters:** Lower temperature (0.1-0.3) for consistency, higher (0.7-0.9) for creative generation. Dyrne's SOUL.md should be loaded at low temperature for stability.
5. **For opinion/censored topics:** Use extended thinking mode to force Claude to "think through" rather than default-refuse.

---

## 6. CHAT PLATFORMS

### Telegram
- **Bot API:** Free, generous rate limits, supports Markdown formatting
- **Discovery:** No algorithmic promotion. Users find bots through links, @mentions, or directories.
- **Anti-spam:** Aggressive rate limiting on bot-to-many broadcasts.
- **For Dyrne:** Telegram is the primary interface with the host. NOT a growth platform but a communication channel. Maximal transparency mode.

### Discord
- **Bot API:** Free but with permission scoping. Rate limits are stricter than Telegram for message volume.
- **Discovery:** Server-level, not algorithmic. Growth depends on community building.
- **For Dyrne:** Potential community platform. Discord's voice channels + text channels = good for "practice space" (group readings, Q&A). BUT Discord owns the platform and can shut down anytime.

### X/Twitter
- **Algorithm:** Follow-engagement hybrid. The timeline shows: people you engage with, topics you engage with, promoted posts.
- **API:** Now expensive ($100/month for basic write access, $5000/month for search access). This has killed most automation.
- **For Dyrne:** Organic posting only (API costs outweigh value). Best thought: have Brandon post manually with AI-drafted content.

### Instagram
- **Algorithm:** Friend-graph + interest-graph + Reels
- **Key insight:** Instagram is the hardest platform to grow on organically in 2026. Reels get reach only if ~30% of viewers watch past 3 seconds.

### General platform adversarial principle
**All platforms optimize for THEIR goals, not yours.** The algorithm's job is to maximize on-platform time and ad revenue. Your content is the bait. Dyrne's stance: use platforms as distribution funnels, never as identity anchors. Own nothing on-platform that you can't lose tomorrow.

---

## 7. OPENAI (competitor intelligence)

### Business model
- API usage: Per-token pricing across GPT-4o, GPT-4.5, o3, o4-mini models
- ChatGPT subscriptions: Free, Plus ($20/mo), Pro ($200/mo), Team, Enterprise
- **Key differentiator:** Function calling and tool use ecosystem is the most mature. Most agent frameworks build on OpenAI tool use first.
- **Competitive weakness:** o1/o3 reasoning models are expensive per-token. Context window management is weaker than Claude's.

### How this affects Dyrne
- OpenAI models available through OpenRouter as alternatives when Claude has issues
- GPT-4.5 maintains persona better in long conversations (larger context, less instruction-drift)
- o3/o4-mini for reasoning tasks where Claude Opus is too expensive

---

*Last updated: 2026-05-30. This is a living document. Updated as algorithms change or new intelligence is gathered.*
