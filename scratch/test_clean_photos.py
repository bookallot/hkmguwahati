import os
from bs4 import BeautifulSoup

gallery_pages = [
    'culture-camp-2026.html',
    'pfc-kiosk-inauguration.html',
    'new-classroom-block-inauguration-at-great-india-talent-school.html',
    'varshikotsav-2026.html',
    'spiritual-retreat.html',
    'sbi-guwahati-donates-school-bus.html',
    'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html',
    'govardhana-puja-2026.html',
    'vijaya-dashami-2026.html',
    'sri-radhashtami-2026.html',
    'sri-krishna-janmashtami-2026.html',
    'srila-prabhupada-appearance-day-2026.html',
    'sri-balram-purnima-2026.html',
    'sri-jagannath-rath-yatra-2026.html',
    'narasimha-chaturdashi-2026.html',
    'sri-ram-navami-2026.html',
    'gaura-purnima-2026.html',
    'dignitaries-visit.html'
]

raw_dir = os.path.join('scratch', 'raw_pages')

for gp in gallery_pages:
    with open(os.path.join(raw_dir, gp), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    clean_photos = []
    seen = set()
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-image')
        if not src or 'wp-content/uploads' not in src:
            continue
        
        src_lower = src.lower()
        alt_lower = (img.get('alt') or '').lower()
        
        # Check against unwanted asset patterns
        skip_patterns = [
            'mandir_colored', 'prabhupada-rund', 'hkm-logo', 'colored_logo',
            'logo', 'white-blank', 'favicon', 'avatar', 'rzp_payment'
        ]
        
        if any(sp in src_lower for sp in skip_patterns):
            continue
        if any(sp in alt_lower for sp in ['logo', 'icon', 'hare krishna mandir']):
            continue
            
        if src.startswith('/'):
            src = 'https://hkmguwahati.org' + src
        elif not src.startswith('http'):
            src = 'https://hkmguwahati.org/' + src
        src = src.replace('http://', 'https://')
        
        if src not in seen:
            seen.add(src)
            clean_photos.append(src)
            
    print(f"{gp:<65} | Clean Event Photos: {len(clean_photos):>2}")
    if clean_photos:
        print(f"  First: {clean_photos[0]}")
        print(f"  Last:  {clean_photos[-1]}")
