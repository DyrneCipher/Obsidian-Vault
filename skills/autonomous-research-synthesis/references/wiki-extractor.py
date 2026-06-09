#!/usr/bin/env python3
"""WikiExtractor — extract clean text from Wikipedia HTML files."""

from html.parser import HTMLParser
import re
import sys

class WikiExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.skip = False
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip = True
        elif tag in ('h1', 'h2', 'h3', 'h4'):
            self.text.append('\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p':
            self.text.append('\n\n')
        elif tag == 'li':
            self.text.append('\n  • ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = False
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.text.append(data.strip())

def extract(input_path, output_path):
    p = WikiExtractor()
    with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
        p.feed(f.read())
    result = ''.join(p.text)
    result = re.sub(r'\n{4,}', '\n\n', result)
    with open(output_path, 'w') as f:
        f.write(result)
    print(f"{output_path}: {len(result)} chars")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: wiki_extractor.py <input.html> <output.txt>")
        sys.exit(1)
    extract(sys.argv[1], sys.argv[2])
