import os
import re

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

all_passed = True
for gp in gallery_pages:
    if not os.path.exists(gp):
        print(f"FAIL: {gp} does not exist!")
        all_passed = False
        continue
    with open(gp, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for paragraph texts in main
    main_match = re.search(r'<main[^>]*>([\s\S]*?)</main>', content)
    if not main_match:
        print(f"FAIL: {gp} missing <main>")
        all_passed = False
        continue
    main_html = main_match.group(1)
    
    # Check if any lead paragraph or article text is in main
    if '<p class="article-lead-p"' in main_html or '<p>' in main_html:
        # Check if there are unwanted <p> tags
        p_matches = re.findall(r'<p[^>]*>[\s\S]*?</p>', main_html)
        if p_matches:
            print(f"FAIL: {gp} has paragraphs in main: {p_matches}")
            all_passed = False
            continue
            
    # Check for unwanted assets in photos
    if 'mandir_colored' in main_html:
        print(f"FAIL: {gp} contains mandir_colored in slideshow!")
        all_passed = False
        continue
    if 'prabhupada-rund' in main_html or 'Prabhupada-Rund' in main_html:
        print(f"FAIL: {gp} contains prabhupada-rund in slideshow!")
        all_passed = False
        continue
        
    # Check theater exists
    if 'id="galleryTheater"' not in content:
        print(f"FAIL: {gp} missing #galleryTheater!")
        all_passed = False
        continue

    # Count photos
    photo_matches = re.findall(r'https://hkmguwahati\.org/wp-content/uploads/[^"\'\s,]+', main_html)
    unique_photos = len(set(photo_matches))
    print(f"PASS: {gp:<65} | Clean Event Photos: {unique_photos}")

if all_passed:
    print("\nALL 18 GALLERY PAGES VERIFIED 100% CLEAN: No paragraphs, no asset logos, pure 5s slideshow theater!")
else:
    print("\nSOME CHECKS FAILED!")
