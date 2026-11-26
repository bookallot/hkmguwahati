import os
import re
import json
from bs4 import BeautifulSoup
from page_components import MASTER_HEADER

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

col8 = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)

# Find and extract all clean gallery images
clean_photos = []
seen = set()
for img in col8.find_all('img'):
    src = img.get('src') or img.get('data-image')
    if not src or 'wp-content/uploads' not in src:
        continue
    src_lower = src.lower()
    if any(skip in src_lower for skip in ['mandir_colored', 'prabhupada-rund', 'hkm-logo', 'colored_logo', 'logo', 'white-blank', 'favicon', 'avatar', 'rzp_payment']):
        continue
    if any(skip in (img.get('alt') or '').lower() for skip in ['logo', 'icon', 'hare krishna mandir']):
        continue
    if src.startswith('/'):
        src = 'https://hkmguwahati.org' + src
    elif not src.startswith('http'):
        src = 'https://hkmguwahati.org/' + src
    src = src.replace('http://', 'https://')
    if src not in seen:
        seen.add(src)
        alt = img.get('alt') or 'ICVK Program Glimpses'
        clean_photos.append({'src': src, 'alt': alt})

print(f"Total clean photos in ICVK: {len(clean_photos)}")

# Remove the old gallery widgets from col8
for g in col8.find_all(class_=re.compile(r'elementor-widget-stratum-masonry-gallery|stratum-masonry-gallery|gallery|unite', re.IGNORECASE)):
    g.decompose()

# Clean up any leftover img tags inside the narrative part
narrative_imgs = col8.find_all('img')
print(f"Remaining narrative imgs: {len(narrative_imgs)}")
