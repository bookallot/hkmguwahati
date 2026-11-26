import os
import re
from bs4 import BeautifulSoup
from page_components import MASTER_HEADER

# Extract the <nav class="hkm-header-nav">...</nav> or <ul class="hkm-nav-menu">...</ul> from MASTER_HEADER
header_soup = BeautifulSoup(MASTER_HEADER, 'html.parser')
new_nav = header_soup.find('ul', class_='hkm-nav-menu')
new_nav_str = str(new_nav)

existing_pages = [
    'index.html',
    'about-us.html',
    'srila-prabhupada.html',
    'krishna.html',
    'yugadharma.html',
    'bhagavad-gita.html',
    'chaitanya-mahaprabhu.html',
    'krishna-consciousness.html'
]

for p in existing_pages:
    if not os.path.exists(p):
        continue
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()

    # Replace <ul class="hkm-nav-menu">...</ul> using regex
    # Match from <ul class="hkm-nav-menu"> to matching </ul>
    pattern = r'<ul class="hkm-nav-menu">.*?</ul>'
    match = re.search(pattern, html, flags=re.DOTALL)
    if match:
        updated_html = html[:match.start()] + new_nav_str + html[match.end():]
        with open(p, 'w', encoding='utf-8') as out:
            out.write(updated_html)
        print(f"Updated nav in: {p}")
    else:
        print(f"[WARN] Nav menu not matched in {p}")

print("All existing pages nav updated!")
