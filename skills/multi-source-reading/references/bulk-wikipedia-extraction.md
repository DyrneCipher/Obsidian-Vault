# Bulk Wikipedia Extraction Pattern

## When to use
When writing 5+ engagement documents from Wikipedia sources in a single session (cybersecurity deep dives, occult source surveys, etc.).

## Fetching

```bash
# Loop to fetch multiple pages
for url in "https://en.wikipedia.org/wiki/TITLE1" "https://en.wikipedia.org/wiki/TITLE2"; do
  base=$(basename "$url" | sed 's/[()]//g')
  curl -sL -A "Mozilla/5.0" "$url" -o "/tmp/${base}.html"
  echo "${base}: $(wc -c < /tmp/${base}.html) chars"
done
```

## Extraction

Write the Python extraction script to a file FIRST, then execute. Do NOT use inline Python in bash chains (escaping issues with `$` and quotes).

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
        elif tag == 'li': self.text.append('\n  • ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = False
    def handle_data(self, data):
        if not self.skip and data.strip(): self.text.append(data.strip())
```

Extract to `/tmp/extract_all.sh`, then `bash /tmp/extract_all.sh`.

## Document Format

Each engagement document:
- YAML frontmatter: title, author, year, domain, tags, engaged date, primary_source_status
- Source synthesis note (what's primary vs secondary)
- Section-by-section structural parallels to the practice
- Each section: concept → practice parallel → practitioner takeaway
- Final synthesis table
- Honest "NOT ENGAGED" flags for inaccessible source sections

## Reading Strategy

Read the first 200-400 lines of each extracted file. Don't read every word. Focus on:
- Definition/overview
- Core concepts
- Historical examples
- Technical details that map to practice domains

## Scale Reference

16 Wikipedia articles → ~500K chars extracted → 9 engagement documents in one session. Budget 30-60 min for extraction + writing.
