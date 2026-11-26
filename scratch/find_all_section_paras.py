import glob, re

all_html = sorted(glob.glob('*.html'))

matches = {}
for f in all_html:
    c = open(f, encoding='utf-8', errors='ignore').read()
    # Find headers with paragraphs
    # 1. <h[1-4][^>]*>.*?</h[1-4]>\s*<p[^>]*>.*?</p>
    found = re.findall(r'(<h[1-4][^>]*>(?:(?!</h[1-4]>).)*</h[1-4]>\s*<p[^>]*>(?:(?!</p>).)*</p>)', c, re.DOTALL | re.IGNORECASE)
    # Filter out footer widgets or cards
    relevant = []
    for match in found:
        # Check if match has section-title or is inside section header
        if 'section-title' in match or 'section-lead' in match or 'subtitle-two' in match or 'subtitle-one' in match or 'section-header' in match:
            relevant.append(match.strip())
        elif 'text-muted' in match and ('Dedicated to spiritual' in match or 'Participate with your' in match):
            relevant.append(match.strip())
            
    if relevant:
        matches[f] = relevant

print(f"Files with section title paragraphs: {len(matches)}")
for f, items in matches.items():
    print(f"=== {f} ({len(items)} items) ===")
    for it in items:
        clean_it = re.sub(r'\s+', ' ', it)
        print("  ", clean_it[:120])
