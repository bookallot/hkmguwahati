import os
from bs4 import BeautifulSoup

all_pages = [
    # Core
    'index.html',
    'about-us.html',
    'srila-prabhupada.html',
    'krishna.html',
    'yugadharma.html',
    'bhagavad-gita.html',
    'chaitanya-mahaprabhu.html',
    'krishna-consciousness.html',
    # Event Gallery (7)
    'culture-camp-2026.html',
    'pfc-kiosk-inauguration.html',
    'new-classroom-block-inauguration-at-great-india-talent-school.html',
    'varshikotsav-2026.html',
    'spiritual-retreat.html',
    'sbi-guwahati-donates-school-bus.html',
    'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html',
    # Festivals Gallery (10)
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
    # Dignitaries (1)
    'dignitaries-visit.html',
    # Initiatives (6)
    'icvk.html',
    'pure-for-cure.html',
    'spiritual-tours.html',
    'krishna-aashraya.html',
    'gokul-school.html',
    'youth-empowerment-club.html',
    # Sevas (8)
    'support-education.html',
    'annadanam-seva.html',
    'support-construction.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'brick-seva.html'
]

passed = 0
for p in all_pages:
    if not os.path.exists(p):
        print(f"[MISSING] {p}")
        continue
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    title = soup.find('title')
    title_text = title.text.strip() if title else 'NO TITLE'
    has_header = bool(soup.find('header', class_='hkm-main-header'))
    has_topbar = bool(soup.find('div', class_='topbar-two-tone'))
    has_footer = bool(soup.find('footer', class_='footer__two'))
    has_nav = bool(soup.find('ul', class_='hkm-nav-menu'))
    file_size = os.path.getsize(p)
    print(f"[OK] {p:<65} | {file_size:>6}B | Topbar:{has_topbar} Header:{has_header} Footer:{has_footer} Nav:{has_nav}")
    passed += 1

print(f"\nSummary: {passed}/{len(all_pages)} files verified successfully on disk!")
