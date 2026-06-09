# Wikipedia Curl Fallback

When `web_search` or `web_extract` fail (Tavily API returns 432 or other errors), extract Wikipedia content directly via curl + Python.

## Trigger

- `web_search` returns error
- `web_extract` returns error
- Any API-dependent web tool is unavailable

## Fallback Command

```bash
curl -sL "https://en.wikipedia.org/wiki/Article_Name" | python3 -c "
import sys, re
content = sys.stdin.read()
paragraphs = re.findall(r'<p[^>]*>(.*?)</p>', content, re.DOTALL)
result = []
for p in paragraphs:
    text = re.sub(r'<[^>]+>', '', p)
    text = re.sub(r'\[[^\]]+\]', '', text)
    text = text.strip()
    if len(text) > 100:
        result.append(text)
print('\n\n'.join(result[:20]))
"
```

## Variations

**For specific sections** (e.g., Themes, Plot):
```bash
curl -sL "URL" | python3 -c "
import sys, re
content = sys.stdin.read()
for keyword in ['Themes', 'Plot', 'Gameplay', 'Synopsis']:
    idx = content.find(keyword)
    if idx > 0:
        text = content[max(0,idx-100):idx+3000]
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\[[^\]]+\]', '', text)
        print(f'=== {keyword} ===')
        print(text[:2000])
"
```

## Pitfalls

- Wikipedia pages load JS-heavy headers — skip them by finding the first `<p>` tag or searching for specific keywords
- Some Wikipedia pages are Cloudflare-blocked from certain IPs — this has NOT been observed from the VPS but may occur
- Non-English Wikipedia: replace `en.wikipedia.org` with the appropriate language subdomain
- Rate limiting: Wikipedia allows reasonable automated access but don't hammer it — space requests naturally

## Why This Works When APIs Fail

Tavily (`web_search`/`web_extract`) is a paid API that can return 432 (client error) when rate-limited, when the account has issues, or when the service is experiencing problems. Direct curl to Wikipedia bypasses the API entirely. Wikipedia's content is public, freely accessible, and the HTML structure is consistent enough for regex-based extraction.
