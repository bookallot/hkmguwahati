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
        print(f"No col-lg-8 in {filename}")
        continue
    
    print(f"\n==================== {filename} ====================")
    clean_imgs = []
    for img in col.find_all('img'):
        src = img.get('src') or img.get('data-image')
        alt = img.get('alt') or ''
        if src and 'wp-content/uploads' in src:
            src_lower = src.lower()
            if any(skip in src_lower for skip in ['logo', 'icon', 'mandir_colored', 'prabhupada-rund', 'white-blank', 'avatar']):
                continue
            if src.startswith('/'):
                src = 'https://hkmguwahati.org' + src
            elif not src.startswith('http'):
                src = 'https://hkmguwahati.org/' + src
            src = src.replace('http://', 'https://')
            clean_imgs.append((src, alt))
    
    print(f"Total clean images in col-lg-8: {len(clean_imgs)}")
    for s, a in clean_imgs[:5]:
        print(f"  {s} (alt: {a})")
