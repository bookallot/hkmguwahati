import os
from bs4 import BeautifulSoup

raw_dir = os.path.join('scratch', 'raw_pages')
files = [f for f in os.listdir(raw_dir) if f.endswith('.html')]

gallery_types = {}

for filename in files:
    with open(os.path.join(raw_dir, filename), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Check for unite gallery or ucaddon
    has_uc = bool(soup.find(class_=lambda c: c and 'uc_compact_image_theme' in c if isinstance(c, str) else False))
    # Check for elementor gallery
    has_elem_gal = bool(soup.find(class_=lambda c: c and 'elementor-image-gallery' in c if isinstance(c, str) else False))
    # Check for display:none on image containers
    hidden_containers = soup.find_all(style=lambda s: s and 'display:none' in s.replace(' ', '') if isinstance(s, str) else False)
    hidden_imgs_count = sum(len(c.find_all('img')) for c in hidden_containers)
    
    total_imgs = len(soup.find_all('img'))
    gallery_types[filename] = {
        'has_uc': has_uc,
        'has_elem_gal': has_elem_gal,
        'hidden_imgs': hidden_imgs_count,
        'total_imgs': total_imgs
    }

for fn, d in sorted(gallery_types.items()):
    if d['has_uc'] or d['hidden_imgs'] > 0:
        print(f"{fn:<65} | UC:{d['has_uc']} | HiddenImgs:{d['hidden_imgs']} | TotalImgs:{d['total_imgs']}")
