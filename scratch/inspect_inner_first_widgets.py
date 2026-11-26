import re

sevas_files = [
    'annadanam-seva.html',
    'brick-seva.html',
    'ekadashi-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'nitya-sevas.html',
    'support-construction.html',
    'support-education.html'
]

for f in sevas_files:
    c = open(f, encoding='utf-8').read()
    main_idx = c.find('<main')
    print(f"=== {f} ===")
    # Look for the first widget in main
    first_sec = re.search(r'<section[^>]*class="[^"]*elementor-top-section[^"]*"[^>]*>([\s\S]*?)</section>', c[main_idx:])
    if first_sec:
        sec_text = first_sec.group(0)
        # Check if it contains a title
        title_match = re.search(r'(<div[^>]*class="[^"]*team__area-title[^"]*"[^>]*>[\s\S]*?</div>)', sec_text)
        if title_match:
            print("  Found inner title in first section:\n ", title_match.group(1).replace('\n', ' '))
        else:
            print("  First section does not contain team__area-title")
            # print start of first section
            print("  Start:", sec_text[:150].replace('\n', ' '))
