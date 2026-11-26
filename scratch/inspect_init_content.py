import os
from bs4 import BeautifulSoup

init_pages = [
    'pure-for-cure.html',
    'krishna-aashraya.html',
    'gokul-school.html',
    'icvk.html',
    'spiritual-tours.html',
    'youth-empowerment-club.html'
]

raw_dir = os.path.join('scratch', 'raw_pages')

for filename in init_pages:
    path = os.path.join(raw_dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    col = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    if not col:
        continue
    
    # Extract text blocks
    print(f"\n==================== {filename} ====================")
    for tag in col.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'p', 'ul']):
        if tag.name in ['h1', 'h2', 'h3', 'h4', 'h5']:
            print(f"[{tag.name.upper()}] {tag.text.strip()}")
        elif tag.name == 'p':
            t = tag.text.strip()
            if len(t) > 20 and not any(skip in t.lower() for skip in ['cookie', 'copyright']):
                print(f"  [P] {t[:120]}...")
        elif tag.name == 'ul':
            items = [li.text.strip() for li in tag.find_all('li')]
            if items:
                print(f"  [UL] {len(items)} items: {items[:3]}...")
