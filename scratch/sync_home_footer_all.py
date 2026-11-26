import re

# 1. Read index.html newsletter + footer
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

sub_idx = index_html.find('<div class="subscribe__area">')
footer_end = index_html.find('</footer>') + len('</footer>')
home_footer_block = index_html[sub_idx:footer_end]

print(f"Extracted home footer block from index.html: {len(home_footer_block)} characters")

# 2. Update MASTER_FOOTER in scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc = f.read()

# Replace from subscribe__area to </footer> inside MASTER_FOOTER
pc_pattern = re.compile(r'(<div class="subscribe__area">[\s\S]*?</footer>)', re.DOTALL)
if pc_pattern.search(pc):
    pc = pc_pattern.sub(home_footer_block, pc, count=1)
    with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
        f.write(pc)
    print("Updated MASTER_FOOTER in scratch/page_components.py")
else:
    print("WARNING: Could not find footer block in scratch/page_components.py")

# 3. Propagate to all 32 pages
target_pages = [
    'annadanam-seva.html', 'brick-seva.html', 'culture-camp-2026.html',
    'dignitaries-visit.html', 'ekadashi-seva.html', 'gaura-purnima-2026.html',
    'gokul-school.html', 'govardhana-puja-2026.html', 'hospital-feeding-seva.html',
    'icvk.html', 'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html',
    'krishna-aashraya.html', 'narasimha-chaturdashi-2026.html', 'narasimha-havan-seva.html',
    'new-classroom-block-inauguration-at-great-india-talent-school.html', 'nitya-sevas.html',
    'pfc-kiosk-inauguration.html', 'pure-for-cure.html', 'sbi-guwahati-donates-school-bus.html',
    'spiritual-retreat.html', 'spiritual-tours.html', 'sri-balram-purnima-2026.html',
    'sri-jagannath-rath-yatra-2026.html', 'sri-krishna-janmashtami-2026.html',
    'sri-radhashtami-2026.html', 'sri-ram-navami-2026.html',
    'srila-prabhupada-appearance-day-2026.html', 'support-construction.html',
    'support-education.html', 'varshikotsav-2026.html', 'vijaya-dashami-2026.html',
    'youth-empowerment-club.html'
]

updated_count = 0
for p in target_pages:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()

    # Find the newsletter or footer start
    idx_start = c.find('<div class="subscribe__area">')
    if idx_start == -1:
        idx_start = c.find('<footer')
        
    idx_end = c.find('</footer>')
    if idx_end != -1:
        idx_end += len('</footer>')
        
    if idx_start != -1 and idx_end != -1:
        c = c[:idx_start] + home_footer_block + c[idx_end:]
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        updated_count += 1
        print(f"Updated footer in {p}")
    else:
        print(f"WARNING: Could not find footer boundaries in {p}")

print(f"\nSuccessfully propagated home page footer and newsletter to {updated_count} pages!")
