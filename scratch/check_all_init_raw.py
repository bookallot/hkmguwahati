import os
import re
from bs4 import BeautifulSoup

init_pages = [
    ('pure-for-cure.html', 'pure-for-cure'),
    ('krishna-aashraya.html', 'krishna-aashraya'),
    ('gokul-school.html', 'gokul-school'),
    ('icvk.html', 'icvk'),
    ('spiritual-tours.html', 'spiritual-tours'),
    ('youth-empowerment-club.html', 'folk-friends-of-lord-krishna')
]

for filename, slug in init_pages:
    raw_path = os.path.join('scratch', 'raw_pages', filename)
    if not os.path.exists(raw_path):
        print(f"NOT FOUND: {raw_path}")
        continue
    with open(raw_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Check for stratum-masonry-gallery or any gallery widgets
    galleries = soup.find_all(class_=re.compile(r'masonry|gallery|unite', re.IGNORECASE))
    
    # All wp images excluding logos
    imgs = []
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-image')
        if src and 'wp-content/uploads' in src:
            if not any(skip in src.lower() for skip in ['logo', 'icon', 'banner', 'mandir_colored', 'prabhupada-rund', 'favicon', 'avatar']):
                imgs.append(src)
    
    print(f"\n=== {filename} ===")
    print(f"Gallery elements found: {len(galleries)}")
    for g in galleries[:3]:
        print("  Gallery class:", g.get('class'))
    print(f"Total non-logo images: {len(imgs)}")
    if imgs:
        print(f"Sample: {imgs[:3]}")
