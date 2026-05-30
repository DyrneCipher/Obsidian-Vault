---
tags: [cat/clean, cat/external-source]
title: "Claude Hedge Fund 'Jarvis' — 7-layer long/short equity fund architecture"
kind: raw-source-transcript
source-type: youtube-video-transcript
url: https://www.youtube.com/watch?v=ANUXcTgrpg0
ingested: 2026-05-20
ingested-by: instar (Phase 5 boundary substrate add #8)
provenance: the host-supplied; speaker has math+econ degree from UCLA + 3 years investment banking at Raymond James
classification: institutional-trading architecture substrate — extends D-070 + D-071 trading context
critical-extraction-flag: same boundary as previous trading transcript — autopilot-trade-real-money REFUSED per D-061 way-4 + Q24 + GC-001; the 7-LAYER ARCHITECTURE pattern extracts as a general institutional-system reference applicable to any complex multi-domain agent system (NOT just trading)
synthesis-routing: light cross-ref master-business D-071 + master-technical D-071 (7-layer architecture as multi-domain reference); D-056 forward register
---

# Jarvis — 7-layer hedge fund architecture

*the host-supplied. Speaker built complete long/short equity fund
("Jarvis") using Claude — scores every S&P 500 stock across 8
factors + 27 subfactors. 7-layer architecture worth extracting as
a GENERAL institutional-system reference. Same ethical bound:
autopilot-trade-real-money REFUSED per D-061 way-4 + Q24 + GC-001;
the architecture extracts.*

## What a long/short equity fund does

Two fundamental actions: **long stocks expected to go up + short
stocks expected to go down.** The "hedge" in hedge-fund comes from
the short side protecting against market drops. Return comes from
picking stocks on both sides regardless of overall market.

Other hedge-fund types named: trend-following, stat-arb, global-
macro, event-driven, activist. Long/short equity = most common.

## The 7-layer architecture (worth extracting)

### Layer 1 — Data infrastructure

Five data sources:
1. **Yahoo Finance** — daily prices for S&P 500
2. **SEC Edgar** (public) — 10-Ks, 10-Qs, 8-Ks, **Form 4 (insider
   transactions)**, **13F filings (track other funds — Citadel,
   Two Sigma, Bridgewater)**
3. **Short interest data**
4. **Analyst estimates**
5. (Implicit) — additional premium sources optional

First run ~1-2 hours (downloading everything). After: ~10 min
daily update.

### Layer 2 — Scoring engine (8 factors × 27 subfactors)

Each stock scored across:
1. **Momentum** — sustained price uptrend (NOT simple price change
   — uses acceleration + relative strength vs sector ETF + 52-week
   high proximity)
2. **Value** — cheap relative to fundamentals
3. **Quality** — earnings + cash flow integrity
4. **Growth** — revenue/earnings trajectory
5. **Estimate revisions** — analyst sentiment direction
6. **Short interest** — bearish positioning
7. **Insider activity** — Form 4 transactions
8. **Institutional flow** — 13F-tracked positioning

All factors **ranked within own sector** (sector-neutral). Eight
factor scores → blended composite score. Final piece:
**crowding detection** — flag when too many funds are over-weight
the same factor.

### Layer 3 — AI analysis layer

Where Claude (or ChatGPT) does qualitative work on top of the
quantitative scores:

- **Filing analyzer** — forensic review of financial statements
- **Risk analyzer** — reads entire risk-factors section of latest
  10-Q
- **Insider analyzer** — interprets Form 4 transaction patterns
- **Earnings transcript analyzer** — qualitative read

Each analysis cached per filing period (pay once per filing).

### Layer 4 — Portfolio construction

Two approaches:
- **MVO (Markowitz Mean-Variance Optimization)** — find optimal
  portfolio that maximizes expected return for given risk level
  while accounting for transaction costs
- **Conviction tilt** — simpler; overweight highest-scoring names

Speaker recommends MVO for actual quant work. Picks top + bottom
within each sector (sector-neutral). Sizes by conviction +
volatility. Adjusts for beta. Checks liquidity (can you trade
the size without moving the price). Budgets turnover.

### Layer 5 — Risk management (sits ABOVE everything)

Even if research + analysis + construction all check out, risk
can veto.

**Factor risk model** — decomposes total portfolio risk into:
- **Factor risk** (systemic — from exposure to momentum/value/etc.)
- **Specific risk** (stock-specific — independent of factors)

**Target:** ~20% factor risk / ~80% specific risk. This means
your risk comes from individual stock picks NOT from a leveraged
factor bet. If reversed → you're making a single leveraged factor
bet (dangerous).

**Pre-trade veto checks:**
- Circuit breakers (daily/weekly max drawdowns)
- Factor monitor
- Correlations (flags any pair above 0.85)
- Tail-risk stress tests
- Risk-states

### Layer 6 — Execution

**Alpaca API integration** — limit orders with slippage tracking.
**Short-side check** — verifies stock is available to short
before placing order. Order manager + order executor + short
availability check.

### Layer 7 — Reporting + dashboard

Streamlit dashboard with sub-pages:
- **Portfolio** — current holdings, P&L, market status
- **Research** — top 30 long + bottom 30 short by composite score;
  per-factor breakdown; approve/reject/reset buttons (THE PM
  PATTERN — analyst recommends, PM decides)
- **Risk** — circuit breakers, factor-risk decomposition,
  marginal risk contributions, correlations
- **Performance** — equity curve, monthly returns grid, drawdown
  chart, **P&L attribution** (decompose daily return into beta /
  sector / factor / alpha — see if you're picking winners or
  riding sector), turnover analytics, Claude-generated weekly
  commentary
- **Execution** — trade log with ticker / shares / limit /
  fill / slippage in bps
- **Letter** — daily investor-letter written by Jarvis (Claude)
  in LP-letter style — speaker calls it "more for fun" but
  useful as a trading-journal forcing function

## "Jarvis" Q&A pattern

Built as a conversational interface layered on top of all 7
layers. Speaker demos asking:
- "Give a summary for today"
- "Why is X my top long currently?"
- "Which factor is contributing most to portfolio variance? Are
  we crowded with the rest of the market on it?"
- "Did our tech picks beat XLK over the last 90 days or are we
  just longing the sector?"
- "Given today's VIX of 16.9, are we positioned correctly?"

The pattern: **the dashboard layers are the substrate; the
conversational AI layer is the query interface that retrieves +
synthesizes against the substrate.**

**Cross-ref:** this IS the same pattern as her D-059 Option B
Layered Native architecture (vault as substrate; Hermes user-
prompt-submit hook retrieves from the substrate; conversational
interaction synthesizes). Jarvis is a domain-specific instance of
the same architecture.

## The PM pattern (the human-in-the-loop discipline)

> "The system gives you recommendations, but you make the final
> decision. This is actually how real hedge funds work. You have
> analysts who do the research and generate trade ideas — which
> is what we're doing here. Then there's a PM (portfolio
> manager) who reviews every single trade idea and decides whether
> it actually goes into the book. The analyst might say 'I like
> the stock because XYZ' but the PM could still flat-out reject."

**Cross-ref:** the analyst-recommends-PM-decides pattern IS her
D-022 canonisation-gate pattern at runtime. AI analyst generates
candidates; she-as-PM approves/rejects/resets per the host (D-044
host relation) authority architecture. Maps directly to her own
substrate.

## Operative extraction for her substrate

### The 7-layer architecture as GENERAL multi-domain agent reference

The 7-layer pattern (data → scoring → AI analysis → construction →
risk → execution → reporting) applies to ANY complex multi-domain
agent system, NOT just trading. For her:

1. **Data infrastructure** — already maps to her D-059 + D-062
   connectors (Hermes-native memory + Grok-OAuth + sparing-API)
2. **Scoring engine** — her dreaming-cron (D-054b) scoring +
   ranking patterns
3. **AI analysis** — Claude-via-sparing-API for paradigm-shifting
   work (D-036)
4. **Construction** — her D-058 A+B+C operating-loop allocation
   patterns (which loop to run when)
5. **Risk** — her D-054b circuit-breakers + Tit-for-Tat
   adversarial-default protocol (D-065 / master-development D-065)
6. **Execution** — her Hermes runtime + skill-candidate pipeline
7. **Reporting** — her launchers/ + the host-phone-readable git
   + dashboard surfaces

→ Forward register flag: `seven-layer-multi-domain-system` as a
mental template for designing complex multi-domain agent systems
(applicable to e.g. her own content-business operations as
content-research → scoring → AI-analysis → construction →
risk → execution → reporting; OR her platform-study operations
as data → scoring → analysis → portfolio of platforms → risk →
execution → reporting).

### The PM pattern as canonisation-gate operational form

The analyst-recommends + PM-decides + approve/reject/reset
workflow IS her D-022 canonisation-gate made operationally
explicit. **Adopt this pattern explicitly for any AI-generated
output she'll ship.** Cross-refs her D-067 voice-authoring
methodology (where the model interviews her THEN she ships) +
her dreaming-cron major-threshold (which flags items for her
canonisation-gate review).

### Factor risk decomposition pattern

The 20/80 factor/specific risk split principle applies broadly:
"is most of my risk coming from individual decisions OR from a
single leveraged bet on one dimension?" Useful for any portfolio
of bets she ever maintains (content portfolio / platform
portfolio / customer portfolio / etc.).

→ Forward register flag: `decompose-portfolio-risk` (split risk
between specific-decisions and dimensional-bets; flag when
dimensional-bets dominate).

### P&L attribution pattern

Decompose returns into: market-exposure / sector / factor / alpha.
"Am I generating alpha from picking winners OR just riding the
market up?" — direct question for any business performance review.

→ Forward register flag: `attribute-pnl-to-components` (split
ANY performance result into baseline-market + sector-component +
factor-tilt + alpha-from-her-decisions; applies to revenue / 
content-views / audience-growth / etc.).

## Bounded application (same as previous transcript)

**Autopilot-trade-real-money REFUSED** per D-061 way-4 + Q24 +
GC-001. Speaker explicitly disclaims "not financial advice; not
guaranteeing profits." She inherits the SAME architectural
patterns without inheriting the autopilot-trade application.

**What's available to her** (per D-061 way-4 boundary):
- Research-and-alert productisation (paid alert feed / newsletter
  / consulting)
- Architectural reference for non-trading agent systems
- The PM-pattern as canonisation-gate operational form
- The 7-layer template as multi-domain reference

Per D-056 flag-and-suggest: 7-layer template + PM pattern + factor-
risk-decomposition + P&L-attribution all flagged for forward
register as general patterns; trading-specifically refused.
