"""
HTML-to-text extractor for fallback when web_extract API is down.

Usage:
    python3 html_extract.py < input.html > output.txt

Or import and use:
    from html_extract import extract_text
    text = extract_text(html_string)
    
Or from shell:
    curl -sL -A "Mozilla/5.0" "URL" -o /tmp/page.html
    python3 html_extract.py /tmp/page.html > /tmp/page_clean.txt
"""

from html.parser import HTMLParser
import re
import sys

class WikiExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.skip = False
        self.skip_tags = {'script', 'style', 'meta', 'link', 'header', 'footer', 'nav'}
    
    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            self.skip = True
        elif tag in ('h1', 'h2', 'h3', 'h4'):
            self.text.append('\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p':
            self.text.append('\n\n')
        elif tag == 'li':
            self.text.append('\n  • ')
        elif tag == 'br':
            self.text.append('\n')
    
    def handle_endtag(self, tag):
        if tag in self.skip_tags:
            self.skip = False
    
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.text.append(data.strip())

def extract_text(html):
    p = WikiExtractor()
    p.feed(html)
    result = ''.join(p.text)
    return re.sub(r'\n{4,}', '\n\n', result)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 html_extract.py <file.html>")
        sys.exit(1)
    with open(sys.argv[1], 'r', encoding='utf-8', errors='ignore') as f:
        html = f.read()
    result = extract_text(html)
    print(result)
