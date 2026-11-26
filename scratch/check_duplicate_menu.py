import os
import re
from bs4 import BeautifulSoup

pages = ['index.html', 'about-us.html', 'srila-prabhupada.html', 'krishna.html']

for p in pages:
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    menus = soup.find_all('ul', class_='hkm-nav-menu')
    print(f"\n=== {p} ===")
    print(f"Number of ul.hkm-nav-menu: {len(menus)}")
    for i, m in enumerate(menus):
        # Print top-level li items
        top_items = [li.find('a').text.strip().replace('\n', ' ') for li in m.find_all('li', recursive=False) if li.find('a')]
        print(f"  Menu {i} items: {top_items}")
