import os
from bs4 import BeautifulSoup
import re

all_html = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('backup')]

checked = 0
errors = []

for fn in sorted(all_html):
    with open(fn, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check topbar
    has_topbar = ('class="top__bar"' in content or 'class="topbar-two-tone"' in content)
    # Check donate online link
    has_donate_btn = 'Donate Online' in content
    # Check contact us link
    has_contact = 'contact us' in content or 'Contact Us' in content
    # Check header
    has_header = '<header class="hkm-main-header"' in content
    # Check nav menu
    has_nav = 'class="hkm-nav-menu"' in content
    
    # Check duplicate menu items in header
    h_start = content.find('<header')
    h_end = content.find('</header>')
    dups = 0
    if h_start != -1 and h_end != -1:
        hdr = content[h_start:h_end]
        init_cnt = len(re.findall(r'INITIATIVE\s*\+', hdr))
        if init_cnt > 1:
            dups = init_cnt

    if not has_topbar or not has_header or not has_nav or dups > 1:
        errors.append(f"{fn}: topbar={has_topbar}, header={has_header}, nav={has_nav}, dups={dups}")
    else:
        checked += 1

print(f"Total HTML files verified: {len(all_html)}")
print(f"Successfully passing files: {checked}")
if errors:
    print("Files with issues:")
    for e in errors:
        print(" ", e)
else:
    print("ALL PAGES PASS VERIFICATION!")
