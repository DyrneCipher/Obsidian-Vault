#!/usr/bin/env python3
"""Extract Seneca letter text from HTML files using regex."""
import re
import os

def extract_letter_lfa(path):
    """Extract the main letter content from an LFA HTML file."""
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Get title
    title_match = re.search(r'<title>(.*?) \|', html)
    title = title_match.group(1) if title_match else "Unknown"
    
    # Extract the entry-content div which contains the actual letter
    content_match = re.search(r'<div class="entry-content"[^>]*>(.*?)</div>\s*<footer', html, re.DOTALL)
    if not content_match:
        content_match = re.search(r'<div class="entry-content"[^>]*>(.*)</div>', html, re.DOTALL)
    if not content_match:
        return title, f"[EXTRACTION FAILED for {path}]"
    
    content = content_match.group(1)
    
    # Remove audio player HTML blocks
    content = re.sub(r'<!--powerpress_player-->.*?</p>\s*</div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div class="powerpress_player".*?</div>', '', content, flags=re.DOTALL)
    
    # Convert headers
    content = re.sub(r'<h2[^>]*>(.*?)</h2>', r'## \1', content)
    content = re.sub(r'<h3[^>]*>(.*?)</h3>', r'### \1', content)
    content = re.sub(r'<h4[^>]*>(.*?)</h4>', r'#### \1', content)
    content = re.sub(r'<h5[^>]*>(.*?)</h5>', r'##### \1', content)
    
    # Convert common tags
    content = re.sub(r'<strong[^>]*>(.*?)</strong>', r'**\1**', content)
    content = re.sub(r'<em[^>]*>(.*?)</em>', r'*\1*', content)
    content = re.sub(r'<p[^>]*>(.*?)</p>', r'\1\n\n', content, flags=re.DOTALL)
    content = re.sub(r'<br\s*/?>', '\n', content)
    content = re.sub(r'<hr\s*/?>', '\n---\n', content)
    content = re.sub(r'<blockquote[^>]*>(.*?)</blockquote>', r'\n> \1\n', content, flags=re.DOTALL)
    content = re.sub(r'<li[^>]*>(.*?)</li>', r'- \1', content, flags=re.DOTALL)
    content = re.sub(r'<ul[^>]*>|</ul>|<ol[^>]*>|</ol>', '', content)
    
    # Remove remaining HTML tags
    content = re.sub(r'<[^>]+>', '', content)
    
    # Decode HTML entities
    for entity, char in [('&#8217;', "'"), ('&#8216;', "'"), ('&#8220;', '"'), 
                          ('&#8221;', '"'), ('&#8211;', '–'), ('&#8212;', '—'),
                          ('&#8218;', ','), ('&#8222;', '"'), ('&#8230;', '…'),
                          ('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'),
                          ('&nbsp;', ' '), ('&#039;', "'")]:
        content = content.replace(entity, char)
    
    # Clean up whitespace
    content = re.sub(r'\n{3,}', '\n\n', content)
    content = content.strip()
    
    return title, content


base_dir = '/opt/data/_agent/workings/derivation-journey-v2'
lfa_dir = os.path.join(base_dir, 'lfa-letters')
split_dir = os.path.join(base_dir, 'letters_split')
output_dir = os.path.join(base_dir, 'seneca_letters_text')
os.makedirs(output_dir, exist_ok=True)

for i in range(1, 43):
    if i == 17:
        # Use pre-extracted version from letters_split (Wikisource HTML has no content)
        split_path = os.path.join(split_dir, f'letter-{i:03d}.txt')
        if os.path.exists(split_path):
            with open(split_path, 'r', encoding='utf-8') as f:
                text = f.read()
            title = f"Letter 17"
            # Skip the header lines
            lines = text.split('\n')
            # Find where the actual letter content starts (after the ==== line)
            start = 0
            for idx, line in enumerate(lines):
                if line.strip().startswith('===='):
                    start = idx + 1
                    break
            text = '\n'.join(lines[start:]).strip()
        else:
            title, text = f"Letter 17", "[No source available]"
    else:
        filename = f'letter-{i:03d}.html'
        path = os.path.join(lfa_dir, filename)
        if not os.path.exists(path):
            # Try without leading zeros
            filename = f'letter-{i}.html'
            path = os.path.join(lfa_dir, filename)
        if os.path.exists(path):
            title, text = extract_letter_lfa(path)
        else:
            title, text = f"Letter {i}", f"[File not found for letter {i}]"
    
    output_path = os.path.join(output_dir, f'letter-{i:03d}.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n{text}")
    
    print(f"Letter {i}: {len(text)} chars - {title}")

print("\nDone! All letters extracted to:", output_dir)
