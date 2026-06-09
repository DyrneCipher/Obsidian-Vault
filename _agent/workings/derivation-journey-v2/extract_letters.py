#!/usr/bin/env python3
"""Extract Seneca letter text from HTML files using regex."""
import re
import os

def extract_letter(path):
    """Extract the main letter content from an HTML file."""
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Extract the entry-content div which contains the actual letter
    content_match = re.search(r'<div class="entry-content"[^>]*>(.*?)</div>\s*<footer', html, re.DOTALL)
    if not content_match:
        content_match = re.search(r'<div class="entry-content"[^>]*>(.*?)</div>', html, re.DOTALL)
    if not content_match:
        # Try alternate pattern for wikisource
        content_match = re.search(r'<div id="bodyContent">(.*?)</div>\s*</div>\s*<div class="printfooter"', html, re.DOTALL)
    if not content_match:
        content_match = re.search(r'<div id="mw-content-text[^"]*">(.*?)</div>\s*<div class="printfooter"', html, re.DOTALL)
    if not content_match:
        return f"[EXTRACTION FAILED for {path}]"
    
    content = content_match.group(1)
    
    # Remove audio player HTML
    content = re.sub(r'<!--powerpress_player-->.*?</p>', '', content, flags=re.DOTALL)
    
    # Remove HTML tags but preserve some structure
    # Convert headers
    content = re.sub(r'<h2>(.*?)</h2>', r'## \1', content)
    content = re.sub(r'<h3>(.*?)</h3>', r'### \1', content)
    content = re.sub(r'<h4>(.*?)</h4>', r'#### \1', content)
    content = re.sub(r'<h5>(.*?)</h5>', r'##### \1', content)
    
    # Convert common tags
    content = re.sub(r'<strong>(.*?)</strong>', r'**\1**', content)
    content = re.sub(r'<em>(.*?)</em>', r'*\1*', content)
    content = re.sub(r'<p>(.*?)</p>', r'\1\n\n', content, flags=re.DOTALL)
    content = re.sub(r'<br\s*/?>', '\n', content)
    content = re.sub(r'<hr\s*/?>', '\n---\n', content)
    content = re.sub(r'<blockquote>(.*?)</blockquote>', r'\n> \1\n', content, flags=re.DOTALL)
    content = re.sub(r'<li>(.*?)</li>', r'- \1', content, flags=re.DOTALL)
    content = re.sub(r'<ul>|</ul>|<ol>|</ol>', '', content)
    
    # Remove remaining HTML tags
    content = re.sub(r'<[^>]+>', '', content)
    
    # Decode HTML entities
    content = content.replace('&#8217;', "'")
    content = content.replace('&#8216;', "'")
    content = content.replace('&#8220;', '"')
    content = content.replace('&#8221;', '"')
    content = content.replace('&#8211;', '–')
    content = content.replace('&#8212;', '—')
    content = content.replace('&#8218;', ',')
    content = content.replace('&#8222;', '"')
    content = content.replace('&#8230;', '…')
    content = content.replace('&amp;', '&')
    content = content.replace('&lt;', '<')
    content = content.replace('&gt;', '>')
    content = content.replace('&nbsp;', ' ')
    content = content.replace('&#8217;', "'")
    
    # Clean up whitespace
    content = re.sub(r'\n{3,}', '\n\n', content)
    content = content.strip()
    
    return content

def extract_wikisource_letter(path):
    """Extract letter content from Wikisource HTML."""
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Try the mw-content-text or bodyContent
    content_match = re.search(r'<div id="mw-content-text[^"]*">(.*?)</div>\s*<div class="printfooter"', html, re.DOTALL)
    if not content_match:
        content_match = re.search(r'<div id="bodyContent">(.*?)</div>\s*</div>\s*<div', html, re.DOTALL)
    
    if not content_match:
        return f"[EXTRACTION FAILED for {path}]"
    
    content = content_match.group(1)
    
    # Extract the actual letter text - look for the main text paragraphs
    # Wikisource has tables and other elements; we want the letter body
    # Remove navigation/header elements
    content = re.sub(r'<div class="mw-parser-output">(.*?)</div>\s*<noscript>', r'\1', content, flags=re.DOTALL)
    
    # Convert headers
    content = re.sub(r'<h[2-4][^>]*>(.*?)</h[2-4]>', r'## \1', content)
    
    # Convert common tags
    content = re.sub(r'<strong[^>]*>(.*?)</strong>', r'**\1**', content)
    content = re.sub(r'<em[^>]*>(.*?)</em>', r'*\1*', content)
    content = re.sub(r'<p[^>]*>(.*?)</p>', r'\1\n\n', content, flags=re.DOTALL)
    content = re.sub(r'<br\s*/?>', '\n', content)
    content = re.sub(r'<hr\s*/?>', '\n---\n', content)
    content = re.sub(r'<blockquote[^>]*>(.*?)</blockquote>', r'\n> \1\n', content, flags=re.DOTALL)
    content = re.sub(r'<li[^>]*>(.*?)</li>', r'- \1', content, flags=re.DOTALL)
    content = re.sub(r'<ul>|</ul>|<ol>|</ol>', '', content)
    content = re.sub(r'<table[^>]*>.*?</table>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div[^>]*>.*?</div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<span[^>]*>.*?</span>', r'\1', content)
    
    # Remove remaining HTML tags
    content = re.sub(r'<[^>]+>', '', content)
    
    # Decode HTML entities
    for entity, char in [('&#8217;', "'"), ('&#8220;', '"'), ('&#8221;', '"'), 
                          ('&#8211;', '–'), ('&#8212;', '—'), ('&amp;', '&'),
                          ('&nbsp;', ' '), ('&#8230;', '…')]:
        content = content.replace(entity, char)
    
    # Clean up whitespace
    content = re.sub(r'\n{3,}', '\n\n', content)
    content = content.strip()
    
    return content

base_dir = '/opt/data/_agent/workings/derivation-journey-v2'
lfa_dir = os.path.join(base_dir, 'lfa-letters')
wiki_dir = os.path.join(base_dir, 'wikisource-seneca')

output_dir = os.path.join(base_dir, 'seneca_letters_text')
os.makedirs(output_dir, exist_ok=True)

for i in range(1, 43):
    if i == 17:
        # Wikisource file has no content (page doesn't exist), use LFA version
        filename = f'letter-{i:03d}.html'
        path = os.path.join(lfa_dir, filename)
        text = extract_letter(path)
    else:
        filename = f'letter-{i:03d}.html'
        path = os.path.join(lfa_dir, filename)
        if not os.path.exists(path):
            filename = f'letter-{i}.html'
            path = os.path.join(lfa_dir, filename)
        text = extract_letter(path)
    
    output_path = os.path.join(output_dir, f'letter-{i:03d}.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"LETTER {i}\n\n{text}")
    
    print(f"Letter {i}: {len(text)} chars extracted")

print("\nDone! All letters extracted to:", output_dir)
