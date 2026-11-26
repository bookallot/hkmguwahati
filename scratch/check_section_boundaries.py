files = [
    'brick-seva.html', 'ekadashi-seva.html', 'hospital-feeding-seva.html',
    'narasimha-havan-seva.html', 'nitya-sevas.html', 'support-construction.html',
    'support-education.html'
]

import re

for f in files:
    c = open(f, encoding='utf-8').read()
    idx = c.find('id="breadcrumbs"')
    sec_start = c.rfind('<section', 0, idx)
    sec_end = c.find('</section>', idx) + len('</section>')
    
    # Check if there is also an unlimited-elements-background-overlay right after it
    after_snippet = c[sec_end:sec_end+300]
    print(f"=== {f} ===")
    print("Length of section to remove:", sec_end - sec_start)
    print("Section opening:", c[sec_start:c.find('>', sec_start)+1])
    print("Followed by:", after_snippet[:100].replace('\n', ' '))
