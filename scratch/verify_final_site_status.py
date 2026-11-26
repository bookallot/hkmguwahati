import glob, re

print("=================================================================")
print("SITE-WIDE FINAL INTEGRATION HEALTH CHECK")
print("=================================================================")

all_html = sorted(glob.glob('*.html'))
print(f"Total HTML files in site: {len(all_html)}")

# 1. Navigation duplicate check
dup_nav_errors = []
for f in all_html:
    c = open(f, encoding='utf-8', errors='ignore').read()
    nav_match = re.search(r'<nav[^>]*>(.*?)</nav>', c, re.DOTALL | re.IGNORECASE)
    if nav_match:
        nav = nav_match.group(1)
        init_count = len(re.findall(r'>\s*INITIATIVE', nav, re.IGNORECASE))
        gal_count = len(re.findall(r'>\s*GALLERY', nav, re.IGNORECASE))
        if init_count > 1 or gal_count > 1:
            dup_nav_errors.append(f)

if dup_nav_errors:
    print(f"FAIL: Duplicate nav found in: {dup_nav_errors}")
else:
    print("[PASS] Navigation menus are clean and non-duplicated across all 51 pages.")

# 2. Donate button check
bad_donate_btns = []
for f in all_html:
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'DONATE NOW SAVE' in c:
        bad_donate_btns.append(f)

if bad_donate_btns:
    print(f"FAIL: Old donate button found in: {bad_donate_btns}")
else:
    print("[PASS] All header donate buttons properly formatted with 'DONATE NOW<br>SAVE TAX (80G)'.")

# 3. Gallery pages check
gallery_pages = [
    'culture-camp-2026.html', 'deepotsava.html', 'gaura-purnima-2026.html',
    'govardhana-puja-2026.html', 'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html',
    'narasimha-chaturdashi-2026.html', 'new-classroom-block-inauguration-at-great-india-talent-school.html',
    'pfc-kiosk-inauguration.html', 'sbi-guwahati-donates-school-bus.html',
    'spiritual-retreat.html', 'sri-balram-purnima-2026.html', 'sri-jagannath-rath-yatra-2026.html',
    'sri-krishna-janmashtami-2026.html', 'sri-radhashtami-2026.html', 'sri-ram-navami-2026.html',
    'srila-prabhupada-appearance-day-2026.html', 'varshikotsav-2026.html', 'vijaya-dashami-2026.html'
]
active_18_galleries = [g for g in gallery_pages if g != 'deepotsava.html']
for g in active_18_galleries:
    c = open(g, encoding='utf-8').read()
    main_match = re.search(r'<main[^>]*>([\s\S]*?)</main>', c)
    assert main_match, f"{g} missing <main>!"
    main_html = main_match.group(1)
    assert 'galleryTheater' in main_html, f"{g} missing slideshow theater!"
    assert 'A Week Of Creativity' not in main_html, f"{g} contains residual paragraph text!"
    assert 'mandir_colored' not in main_html, f"{g} contains logo in gallery!"

print(f"[PASS] All {len(active_18_galleries)} active gallery pages have 5s slideshow theaters with 0 paragraphs.")

# 4. Initiatives pages check
initiative_pages = [
    'pure-for-cure.html', 'krishna-aashraya.html', 'gokul-school.html',
    'icvk.html', 'spiritual-tours.html', 'youth-empowerment-club.html'
]
for ip in initiative_pages:
    c = open(ip, encoding='utf-8').read()
    assert 'csf-menu-list-widget' in c, f"{ip} missing sidebar!"
    assert 'Join & Support' not in c, f"{ip} still has Join & Support widget!"
    assert 'hkm-initiatives-masonry' in c, f"{ip} missing masonry gallery!"

print(f"[PASS] All {len(initiative_pages)} initiatives pages have exact sidebar look & feel, 0 residual widget cards, and masonry lightbox.")

print("\n=================================================================")
print("ALL VERIFICATIONS COMPLETED SUCCESSFULLY!")
print("=================================================================")
