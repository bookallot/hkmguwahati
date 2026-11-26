import os
from bs4 import BeautifulSoup
from urllib.parse import urlparse

raw_dir = os.path.join('scratch', 'raw_pages')
files = [f for f in os.listdir(raw_dir) if f.endswith('.html')]

all_imgs = set()

for filename in files:
    filepath = os.path.join(raw_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    for img in soup.find_all('img'):
        src = img.get('src')
        if src and ('hkmguwahati.org' in src or src.startswith('http')):
            all_imgs.add(src)

print(f"Total unique remote image URLs: {len(all_imgs)}")
