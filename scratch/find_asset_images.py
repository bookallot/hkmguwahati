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

unwanted = []

for gp in gallery_pages:
    with open(os.path.join(raw_dir, gp), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    for img in soup.find_all('img'):
        src = img.get('src', '') or img.get('data-image', '')
        # Check for logos, temple building cutouts, icons, etc.
        for kw in ['logo', 'colored_logo', 'mandir', 'cutout', 'hkm-logo', 'white-blank', 'prabhupada', 'temple']:
            if kw in src.lower():
                unwanted.append((gp, src, img.get('alt', '')))

print(f"Total potential asset matches: {len(unwanted)}")
for u in set(unwanted):
    print(f"{u[0]}: {u[1]} (alt: {u[2]})")
