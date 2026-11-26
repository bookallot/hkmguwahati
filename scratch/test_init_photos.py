import os
from bs4 import BeautifulSoup

def get_clean_photos(filename, extra_files=[]):
    photos = []
    seen = set()
    files_to_check = [filename] + extra_files
    for fn in files_to_check:
        p = os.path.join('scratch', 'raw_pages', fn)
        if not os.path.exists(p):
            continue
        with open(p, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        for img in soup.find_all('img'):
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
                alt = img.get('alt') or fn.replace('.html', '').replace('-', ' ').title()
                photos.append({'src': src, 'alt': alt})
    return photos

init_pages = [
    ('pure-for-cure.html', ['pfc-kiosk-inauguration.html', 'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html']),
    ('krishna-aashraya.html', []),
    ('gokul-school.html', []),
    ('icvk.html', []),
    ('spiritual-tours.html', []),
    ('youth-empowerment-club.html', [])
]

for fn, extra in init_pages:
    pts = get_clean_photos(fn, extra)
    print(f"{fn:<30} Clean Photos: {len(pts)}")
    if pts:
        print(f"  First: {pts[0]['src']}")
        print(f"  Last:  {pts[-1]['src']}")
