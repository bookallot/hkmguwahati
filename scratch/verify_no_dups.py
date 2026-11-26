import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
issues = []

for fn in sorted(html_files):
    with open(fn, 'r', encoding='utf-8') as f:
        content = f.read()
    
    h_start = content.find('<header')
    h_end = content.find('</header>')
    if h_start != -1 and h_end != -1:
        header = content[h_start:h_end]
        init_count = len(re.findall(r'INITIATIVE\s*\+', header))
        gallery_count = len(re.findall(r'GALLERY\s*\+', header))
        sevas_count = len(re.findall(r'SEVAS\s*\+', header))
        
        if init_count != 1 or gallery_count != 1 or sevas_count != 1:
            issues.append(f"{fn}: INITIATIVE={init_count}, GALLERY={gallery_count}, SEVAS={sevas_count}")

print(f"Total HTML files checked: {len(html_files)}")
if issues:
    print("Issues found:")
    for iss in issues:
        print(" ", iss)
else:
    print("PERFECT! In every single HTML file, GALLERY +, INITIATIVE +, and SEVAS + appear EXACTLY ONCE!")
