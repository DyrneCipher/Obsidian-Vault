---
name: web-researcher
description: Advanced web research — search, extract, and synthesize information from multiple sources. Use when the user needs research, fact-checking, competitive analysis, or information gathering.
version: "1.0.0"
license: MIT
compatibility: Works with all Hermes backends. Optional TAVILY_API_KEY for enhanced results.
metadata:
  author: hermeshub
  hermes:
    tags: [research, web-search, extraction, summarization]
    category: research
    fallback_for_toolsets: [web]
required_environment_variables:
  - name: TAVILY_API_KEY
    prompt: Tavily API key (optional, enhances search quality)
    help: Get a free key at https://tavily.com
    required_for: enhanced search quality
---

# Web Researcher

Multi-source research agent with structured synthesis.

## When to Use
- User asks to research a topic, company, person, or technology
- User needs competitive analysis or market research
- User wants fact-checking or source verification
- User needs summarized information from multiple web sources

## Procedure
1. Parse the research query to identify key topics and constraints
2. Generate 3-5 diverse search queries covering different angles
3. Execute searches in parallel using available search tools
4. For each promising result, extract the full page content
5. Cross-reference facts across multiple sources
6. Synthesize findings into a structured report with citations
7. Flag any conflicting information between sources
## Research Output Format

```markdown
# Research: [Topic]

## Key Findings
- Finding 1 (Source: [url])
- Finding 2 (Source: [url])

## Detailed Analysis
[Structured analysis with inline citations]

## Sources
1. [Title](url) - Relevance: High/Medium/Low
2. [Title](url) - Relevance: High/Medium/Low

## Confidence & Gaps
- Confidence: High/Medium/Low
- Information gaps: [what couldn't be verified]
```

## Competitive App Analysis Sub-Procedure

When asked to research apps in a niche (tarot, horoscope, divination, etc.):

1. **Search queries to run** (execute in parallel):
   - "best [niche] apps 2026" / "top [niche] apps" / "[niche] app review"
   - "[niche] app pricing" / "[niche] app subscription cost"
   - "[niche] app market size 2026" / "[niche] industry report"
   - "[competitor name] features" / "[competitor name] reviews"

2. **Per app, extract and record:**
   - Name, platform (iOS/Android/web), price/subscription model
   - Core features (quiz, daily reading, journal, community, etc.)
   - What it does BETTER than others (unique features)
   - What it does WORSE (review complaints, missing features)
   - Rating + review count (App Store / Play Store / Trustpilot)
   - AI vs human approach

3. **Build a comparison matrix:**

   | Feature | App 1 | App 2 | App 3 | Gap |
   |---|---|---|---|---|
   | Daily reading | ✅ | ✅ | ✅ | Saturated |
   | [Unique feature] | ❌ | ❌ | ✅ | Opportunity |

4. **Identify the gap row** — the feature no competitor offers. This is the positioning opportunity.

5. **Price benchmarking table:**

   | Tier | App A | App B | Market avg |
   |---|---|---|---|
   | Free | ✅ | Limited | — |
   | Monthly | £X.XX | £X.XX | £X.XX |
   | Annual | £XX | £XX | £XX |

6. **Write the synthesis.** The key output is NOT a list of apps — it's the **gap analysis**: what's underserved, where the white space is, what price point is uncontested.

**Pitfall:** Don't stop at "here are the top 10 apps and their features." The point is the gap. The host wants to know: "What can I build that none of these do?"

**Pitfall:** Don't skip price research. Market positioning without pricing data is incomplete.

## Tool-Failure Fallback Procedure

When `web_search` (Tavily) returns 429/432 rate limits or DDG returns CAPTCHAs:

0. **DuckDuckGo HTML search** — the fastest working fallback. No API key needed:
   ```bash
   curl -sL "https://html.duckduckgo.com/html/?q=YOUR+QUERY" -A "Mozilla/5.0"
   ```
   Pipe to Python for clean snippet extraction:
   ```python
   import sys, re
   content = sys.stdin.read()
   results = re.findall(r'result__snippet[^>]*>(.*?)</a', content, re.DOTALL)
   for r in results[:10]:
       text = re.sub(r'<[^>]+>', '', r).strip()
       if len(text) > 30:
           print(text[:300]); print()
   ```
   To extract URLs: `grep -oP 'href="(https?://[^"]+)"'` on the raw HTML.

   For JS-rendered apps and static data files, fetch directly from known URLs:
   ```bash
   curl -sL "https://raw.githubusercontent.com/USER/REPO/main/FILE.js" -o /tmp/data.js
   ```
   Then extract data structures from minified JS:
   ```python
   import re, json
   with open('/tmp/data.js') as f:
       js = f.read()
   # Find JSON arrays with id fields (common pattern for quiz/game data)
   matches = re.findall(r'\[[\s]*\{[^}]*"id"[^}]*\}(?:[\s]*,\s*\{[^}]*"id"[^}]*\})*\]\s*;', js, re.DOTALL)
   if matches:
       data = json.loads(matches[0])  # Parse as JSON
   ```

1. **Switch to direct URL fetching via `curl`** inside `execute_code`:
   ```python
   subprocess.run(["curl", "-sL", "--max-time", "20",
       "-H", "User-Agent: Mozilla/5.0 ...", url])
   ```
2. **Strip HTML in Python** (don't try to read JS-rendered pages raw):
   ```python
   import re
   text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL|re.IGNORECASE)
   text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL|re.IGNORECASE)
   text = re.sub(r'<[^>]+>', ' ', text)
   text = text.replace('&amp;', '&').replace('&nbsp;', ' ')
   ```
3. **Go straight to Wikipedia** — `https://en.wikipedia.org/wiki/[Topic]` is static, comprehensive, no JS required. Extract specific sections by keyword search within the stripped text.
4. **Go to known static content pages** — docs sites (developers.openai.com, docs.anthropic.com), TLDL pricing pages, lite.duckduckgo.com (one shot before CAPTCHA).
5. **Rate-limit yourself**: sleep 1-1.5s between requests when batch-fetching.
6. **Don't retry the same failing tool more than twice** — switch method, don't loop.

Key insight: Tavily and DDG are nice but unreliable. Wikipedia via curl is the bedrock fallback that almost always works.

## Dual-API-Down Fallback (Wikipedia + HTMLParser)

When BOTH `web_search` and `web_extract` return 400/432 errors simultaneously (common during API outages):

1. **Wikipedia is the primary fallback** — fetch directly:
   ```
   curl -sL -A "Mozilla/5.0" "https://en.wikipedia.org/wiki/<Article>" -o /tmp/article.html
   ```
2. **Use Python HTMLParser (not regex) for extraction** — regex stripping produces garbage on Wikipedia's complex HTML. Use this pattern:
   ```python
   from html.parser import HTMLParser
   import re
   
   class WikiExtractor(HTMLParser):
       def __init__(self):
           super().__init__()
           self.text = []
           self.skip = False
       def handle_starttag(self, tag, attrs):
           if tag in ('script', 'style'): self.skip = True
           elif tag in ('h1','h2','h3','h4'): self.text.append('\n' + '#' * int(tag[1]) + ' ')
           elif tag == 'p': self.text.append('\n\n')
           elif tag == 'li': self.text.append('\n  - ')
       def handle_endtag(self, tag):
           if tag in ('script', 'style'): self.skip = False
       def handle_data(self, data):
           if not self.skip and data.strip(): self.text.append(data.strip())
   
   p = WikiExtractor()
   with open('/tmp/article.html', 'r', encoding='utf-8', errors='ignore') as f:
       p.feed(f.read())
   result = ''.join(p.text)
   result = re.sub(r'\n{4,}', '\n\n', result)
   ```
3. **Batch-fetch multiple articles** — write all URLs to a bash script and run once. Wikipedia articles are static, no JS rate limiting beyond normal.
4. **Known working Wikipedia URLs for cybersecurity curriculum:** Operating system, Computer network, Cyberwarfare, Cryptography, Buffer overflow, Return-oriented programming, SQL injection, Malware, Reverse engineering, Computer virus, Ransomware, Botnet, Advanced persistent threat, Algorithm, Graph theory, Dynamic programming, Big O notation.

## Pitfalls
- Always cite sources — never present research without attribution
- Cross-reference claims across at least 2 sources
- Note when information is from a single source only
- Be explicit about information freshness and publication dates
- Distinguish between facts, analysis, and speculation
- **Don't present raw web_search output as synthesized research** — cross-reference and integrate first
- **Read the user's intent:** When the user says "there is a reason I'm asking" or "figure out why this matters," the deliverable is NOT just the topic — it's the *meta-pattern*. Step back after the research and ask: what specifically from this user's situation, projects, or prior conversations makes this research relevant? Name that connection explicitly. The synthesis should end with "here's what this means for you" — not just "here's what I found."

## Reference Files

- `references/frontier-ai-models-2026.md` — Pricing, profiles, and trends for all major frontier AI models. **Snapshot: June 2026 — verify prices before making decisions.**
- `references/sao-accel-world-cardinal-brain-burst.md` — Cardinal System architecture, AI taxonomy (top-down vs bottom-up), Brain Burst mechanics, SAO→Accel World connected timeline. Useful case study for: emergent AI, system architecture lore analysis, death-game-to-game evolution patterns.

## Verification
- Every claim should have at least one source URL
- Key facts should be cross-referenced across sources
- Report should explicitly state confidence level
