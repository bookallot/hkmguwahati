import os
import re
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

for fn in init_pages:
    p = os.path.join(raw_dir, fn)
    with open(p, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    col8 = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    if not col8:
        continue

    # Extract all elements of interest: images, headings, paragraphs, lists
    print(f"\n==================== {fn} ====================")
    elements = col8.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'p', 'ul', 'img'])
    print(f"Total key elements: {len(elements)}")
    for el in elements[:8]:
        if el.name == 'img':
            src = el.get('src') or el.get('data-image')
            print(f"  [IMG] {src}")
        elif el.name.startswith('h'):
            print(f"  [{el.name.upper()}] {el.text.strip()}")
        elif el.name == 'p':
            print(f"  [P] {el.text.strip()[:80]}...")
        elif el.name == 'ul':
            print(f"  [UL] {len(el.find_all('li'))} items")
