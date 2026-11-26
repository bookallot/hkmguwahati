from bs4 import BeautifulSoup
import re

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    raw = f.read()

# Search for csf-menu-list or sidebar-item-solution in raw html or style tags
soup = BeautifulSoup(raw, 'html.parser')
for s in soup.find_all('style'):
    txt = s.text
    if 'csf-menu-list' in txt or 'all__sidebar-item-solution' in txt or 'menu-our-solution' in txt:
        print("FOUND IN STYLE TAG:")
        print(txt[:1000])

# Check all linked css files for sidebar styles
import os
for root, dirs, files in os.walk('css'):
    for f in files:
        if f.endswith('.css'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as cfile:
                c = cfile.read()
                if 'menu-our-solution' in c or 'all__sidebar-item-solution' in c:
                    print(f"FOUND IN {p}!")
                    for m in re.finditer(r'[^{}]*(?:menu-our-solution|all__sidebar-item-solution)[^{}]*\{[^{}]*\}', c):
                        print(m.group(0))
