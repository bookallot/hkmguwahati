import os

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

clean = True
for gp in gallery_pages:
    with open(gp, 'r', encoding='utf-8') as f:
        c = f.read()
    has_ref1 = 'Explore Our Social & Spiritual Initiatives' in c or 'hk-initiative-grid' in c
    has_slideshow = 'id="galleryTheater"' in c
    has_topbar = 'class="top__bar"' in c
    has_header = 'class="hkm-main-header"' in c
    has_footer = 'class="footer__two' in c
    print(f"{gp:<65} | Ref1 Present: {has_ref1:<5} | Slideshow: {has_slideshow:<5} | Topbar: {has_topbar} | Header: {has_header}")
    if has_ref1 or not has_slideshow or not has_topbar:
        clean = False

if clean:
    print("\nVERIFIED: Reference 1 initiatives section is completely REMOVED from all 18 gallery pages, and 5s Slideshow Theater is present in all of them!")
else:
    print("\nWARNING: Some pages failed verification.")
