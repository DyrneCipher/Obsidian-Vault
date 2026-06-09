# Wikipedia HTML Extraction Pattern

## When to Use

When extracting content from Wikipedia HTML files (downloaded via `curl`), use this pattern instead of the basic fallback in the main SKILL.md. This pattern is specifically tuned for Wikipedia's article structure and handles section headings, lists, and reference markers correctly.

## The Pattern

```python
from html.parser import HTMLParser
import re

class WikiExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.skip = False
        self.skip_tags = {'script', 'style'}
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip = True
        elif tag in ('h1','h2','h3','h4'): self.text.append('\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p': self.text.append('\n\n')
        elif tag == 'li': self.text.append('\n  • ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = False
    def handle_data(self, data):
        if not self.skip and data.strip(): self.text.append(data.strip())

# Usage:
p = WikiExtractor()
with open('/tmp/page.html', 'r', encoding='utf-8', errors='ignore') as f:
    p.feed(f.read())
result = ''.join(p.text)
result = re.sub(r'\n{4,}', '\n\n', result)
with open('/tmp/page_clean.txt', 'w') as f:
    f.write(result)
```

## Batch Extraction

For multiple files, wrap in a loop (write to a shell script and execute via `bash /tmp/extract.sh`):

```python
files = [
    ('/tmp/page1.html', '/tmp/page1_clean.txt'),
    ('/tmp/page2.html', '/tmp/page2_clean.txt'),
]
for inp, out in files:
    p = WikiExtractor()
    with open(inp, 'r', encoding='utf-8', errors='ignore') as f:
        p.feed(f.read())
    r = ''.join(p.text)
    r = re.sub(r'\n{4,}', '\n\n', r)
    with open(out, 'w') as f:
        f.write(r)
    print(f"{out}: {len(r)} chars")
```

## Verification

Always verify extraction quality:
1. Read first 50 lines — confirm it's the right article
2. Check section headings are preserved (lines starting with `#`)
3. Confirm no HTML tags leaked through
4. Check character count (Wikipedia articles: 10K-100K chars typical)

## Known Limitations

- Does not handle Wikipedia infoboxes (appear as raw text)
- Does not strip reference markers like `[1]`, `[2]`
- Navigation sidebar content may be included if not in script/style tags
- For very large articles (>100K chars), verify output in sections
