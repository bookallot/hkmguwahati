import os
import json
from bs4 import BeautifulSoup

raw_dir = os.path.join('scratch', 'raw_pages')
files = [f for f in os.listdir(raw_dir) if f.endswith('.html')]

report = []

for filename in sorted(files):
    filepath = os.path.join(raw_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    title = soup.find('title')
    title_text = title.text.strip() if title else ''
    
    # Check for elementor root
    elementor_div = soup.find('div', class_=lambda c: c and 'elementor' in c and ('elementor-page' in c or 'elementor-type-wp-page' in c or 'elementor-type-page' in c) if isinstance(c, str) else False)
    if not elementor_div:
        elementor_div = soup.find('div', class_='elementor')
    
    # Check post id
    post_id = None
    if elementor_div:
        post_id = elementor_div.get('data-elementor-id')
        if not post_id:
            for cls in elementor_div.get('class', []):
                if cls.startswith('elementor-') and cls[10:].isdigit():
                    post_id = cls[10:]
                    break
    
    # Check images
    img_tags = soup.find_all('img')
    img_srcs = [img.get('src') for img in img_tags if img.get('src')]
    
    # Elementor css links
    css_links = [l['href'] for l in soup.find_all('link', rel='stylesheet') if 'href' in l.attrs]
    post_css = [c for c in css_links if 'post-' in c]
    
    report.append({
        'filename': filename,
        'title': title_text,
        'post_id': post_id,
        'has_elementor': bool(elementor_div),
        'sections_count': len(elementor_div.find_all('section')) if elementor_div else 0,
        'img_count': len(img_tags),
        'post_css': post_css
    })

print(f"Total pages analyzed: {len(report)}")
for r in report:
    print(f"{r['filename']} | post_id={r['post_id']} | sections={r['sections_count']} | imgs={r['img_count']} | post_css={r['post_css']}")
