# Web Fallback Methods

When `web_search` or `web_extract` fail (Tavily API returns 432 or other errors), use these direct curl methods instead of giving up.

## Trigger

- `web_search` returns 432 or any API error
- `web_extract` returns 432 or any API error
- Any API-dependent web tool is unavailable
- Browser (Camofox) is not running

## Fallback Methods

### 1. DuckDuckGo HTML Search (general web search replacement)

```bash
curl -sL "https://html.duckduckgo.com/html/?q=QUERY+TERMS" -A "Mozilla/5.0" | python3 -c "
import sys, re
content = sys.stdin.read()
# Extract result snippets
results = re.findall(r'result__snippet[^>]*>(.*?)</a', content, re.DOTALL)
for r in results[:10]:
    text = re.sub(r'<[^>]+>', '', r).strip()
    if len(text) > 30:
        print(text[:300])
        print()
"
```

**For finding specific files/data within a known repository:**
```bash
# List files in a GitHub repo
curl -sL "https://html.duckduckgo.com/html/?q=site%3Agithub.com+org+repo+filename+ext" -A "Mozilla/5.0" | python3 -c "
...
"
```

### 2. GitHub raw files (JS data, JSON, etc.)

When you need data from a JS-rendered web app (e.g., quiz questions, configuration), fetch the raw source files directly from GitHub:

```bash
# Fetch raw file content
curl -sL "https://raw.githubusercontent.com/USER/REPO/BRANCH/path/to/file.js"

# First, find the file listing via DuckDuckGo or GitHub API
curl -sL "https://api.github.com/repos/USER/REPO/contents/" | python3 -c "
import json, sys
data = json.load(sys.stdin)
for item in data:
    print(item['name'], item.get('type',''))
"
```

**Example that worked:** bdsmtest.org questions were in `questions.js` on GitHub at `https://raw.githubusercontent.com/bdsmtests/bdsmtests.github.io/main/questions.js` — fetched directly, parsed as JSON array.

### 3. Wikipedia article extraction

```bash
curl -sL "https://en.wikipedia.org/wiki/Article_Name" | python3 -c "
import sys, re
content = sys.stdin.read()
paragraphs = re.findall(r'<p[^>]*>(.*?)</p>', content, re.DOTALL)
result = []
for p in paragraphs:
    text = re.sub(r'<[^>]+>', '', p)
    text = re.sub(r'\\[[^\\]]+\\]', '', text)
    text = text.strip()
    if len(text) > 100:
        result.append(text)
print('\\n\\n'.join(result[:20]))
"
```

### 4. Direct site curl + regex extraction

For any accessible page (not blocked by Cloudflare):

```bash
curl -sL "URL" -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36" | python3 -c "
import sys, re
content = sys.stdin.read()
text = re.sub(r'<[^>]+>', ' ', content)
text = re.sub(r'\s+', ' ', text)
print(text[:5000])
"
```

## Decision Tree

```
web_search fails?
├── Need general search → DuckDuckGo HTML curl
├── Need Wikipedia → Wikipedia curl
├── Need data from known site → Direct curl + regex
├── Need data from GitHub repo → raw.githubusercontent.com
└── All fail? → Write from existing knowledge, flag for re-fetch
```

## Pitfalls

- Wikipedia pages load JS-heavy headers — skip them by finding the first `<p>` tag
- Some Wikipedia pages are Cloudflare-blocked from certain IPs — not observed from VPS
- Non-English Wikipedia: replace `en.wikipedia.org` with the appropriate language subdomain
- Wikipedia rate limiting: space requests naturally
- DuckDuckGo HTML returns different structure than the API — parse `result__snippet` class, not `result__a`
- GitHub raw files: no rate limit concerns for public repos, but respect cache headers
- JS-rendered web apps (React, Vue, etc.) won't have useful data in the initial HTML — find the data files (JS, JSON, API endpoints) and fetch those instead

## When ALL Direct Methods Fail → Write From Knowledge

Per self-authoring item 80: If ALL external data tools fail, write from existing knowledge, clearly marking: "Engaged from knowledge — re-fetch when tools available". Log what needs re-fetching in daily notes. DO NOT stall.

## Why This Works When APIs Fail

Tavily (`web_search`/`web_extract`) is a paid API that returns 432 when rate-limited. Direct curl bypasses the API entirely. Wikipedia, DuckDuckGo HTML, and GitHub raw files are all public and freely accessible.
