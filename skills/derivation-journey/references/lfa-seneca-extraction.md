# LFA Seneca Letters HTML Extraction Pattern

## Source
lettersfromastoic.net hosts the Gummere translation of all 124 Seneca letters as individual WordPress pages.

## Download Pattern
```bash
curl -sL "https://www.lettersfromastoic.net/letter-N/" -o /tmp/letter-N.html
```

## Extraction (Python)
```python
import re

def extract_lfa_letter(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        html = f.read()
    html = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.DOTALL|re.IGNORECASE)
    for tag in ['p','div','br','h1','h2','h3','h4','h5','h6','li','tr']:
        html = re.sub(f'</{tag}>', '\n', html, flags=re.IGNORECASE)
    text = re.sub(r'<[^>]+>', ' ', html)
    text = text.replace('&nbsp;',' ').replace('&amp;','&').replace('&#8217;',"'")
    text = text.replace('&#8220;','\u201c').replace('&#8221;','\u201d').replace('&#8212;','\u2014')
    text = text.replace('&#8230;','\u2026').replace('&quot;','"')
    lines = text.split('\n')
    start = 0
    for i, line in enumerate(lines):
        if re.match(r'Letter\s+\d+', line.strip(), re.IGNORECASE) or 'From Seneca to Lucilius' in line.strip():
            start = i; break
    text = '\n'.join(lines[start:])
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    for marker in ['About','Copyright','Subscribe','Podcast']:
        idx = text.find('\n' + marker)
        if idx > 500: text = text[:idx]; break
    return text.strip()
```

## Coverage: Letters 1-99 on LFA. Letters 100-124 NOT on LFA.
