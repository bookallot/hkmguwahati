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
    raw_path = os.path.join(raw_dir, gp)
    with open(raw_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Extract all gallery images
    # Check uc_ image containers or elementor images
    imgs = []
    seen = set()
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-image')
        if src and ('wp-content/uploads' in src):
            if not any(skip in src for skip in ['logo', 'icon', 'banner', 'colored_logo']):
                # Standardize to full https://hkmguwahati.org URL
                if src.startswith('/'):
                    src = 'https://hkmguwahati.org' + src
                elif not src.startswith('http'):
                    src = 'https://hkmguwahati.org/' + src
                src = src.replace('http://', 'https://')
                if src not in seen:
                    seen.add(src)
                    alt = img.get('alt', '')
                    imgs.append({'src': src, 'alt': alt})
    
    # Check intro paragraph
    paras = [p.text.strip() for p in soup.find_all('p') if len(p.text.strip()) > 30 and 'cookie' not in p.text.lower() and 'copyright' not in p.text.lower()]
    print(f"{gp:<65} | Photos: {len(imgs):>2} | Paras: {len(paras)}")
