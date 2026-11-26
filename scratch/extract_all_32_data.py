import os
import re
from bs4 import BeautifulSoup
import json

raw_dir = os.path.join('scratch', 'raw_pages')
files = [f for f in os.listdir(raw_dir) if f.endswith('.html')]

data = {}

for filename in sorted(files):
    filepath = os.path.join(raw_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Page title
    title_tag = soup.find('title')
    raw_title = title_tag.text.strip() if title_tag else filename[:-5]
    clean_title = re.sub(r'\s*-\s*HARE KRISHNA MANDIR.*', '', raw_title, flags=re.IGNORECASE).strip()
    
    # Remove unwanted tags
    for s in soup(['header', 'footer', 'nav', 'script', 'style', 'noscript', 'meta', 'link']):
        s.decompose()
        
    main = soup.find('main') or soup.find(id='primary') or soup.find('article') or soup.body
    
    # Extract banner image if any
    banner_img = None
    for img in main.find_all('img'):
        src = img.get('src', '')
        if any(b in src.lower() for b in ['banner', 'header', '1920x', 'bg-', 'hero']):
            banner_img = src
            break
            
    # Extract all headings
    headings = []
    for h in main.find_all(['h1', 'h2', 'h3', 'h4']):
        htxt = h.text.strip()
        if htxt and len(htxt) > 2 and htxt not in ['Share this:', 'Related Posts', 'Navigation']:
            headings.append({'level': h.name, 'text': htxt})
            
    # Extract all paragraphs
    paras = []
    for p in main.find_all('p'):
        ptxt = p.text.strip()
        if ptxt and len(ptxt) > 15 and not ptxt.startswith('©') and not 'copyright' in ptxt.lower():
            paras.append(ptxt)
            
    # Extract all images
    imgs = []
    seen = set()
    for img in main.find_all('img'):
        src = img.get('src', '')
        alt = img.get('alt', '')
        if src and src.startswith('http') and src not in seen:
            if not any(skip in src for skip in ['logo', 'icon', 'arrow', 'rzp_payment', 'blank.png', 'avatar']):
                seen.add(src)
                imgs.append({'src': src, 'alt': alt})
                
    data[filename] = {
        'clean_title': clean_title,
        'headings': headings,
        'paras': paras,
        'images_count': len(imgs),
        'images': imgs,
        'banner_img': banner_img
    }

print(f"Extracted info for {len(data)} pages.")
with open('scratch/extracted_32_pages.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

for fn, d in list(data.items())[:10]:
    print(f"{fn} -> Title: '{d['clean_title']}' | Headings: {len(d['headings'])} | Paras: {len(d['paras'])} | Images: {d['images_count']}")
