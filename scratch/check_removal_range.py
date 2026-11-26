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
    
    # Check if there is an unlimited-elements-background-overlay
    overlay_idx = c.find('class="unlimited-elements-background-overlay"', sec_end)
    if overlay_idx != -1 and overlay_idx < sec_end + 100:
        template_end = c.find('</template>', overlay_idx)
        div_end = c.find('</div>', template_end) + len('</div>')
        removal_end = div_end
    else:
        removal_end = sec_end
        
    next_content = c[removal_end:removal_end+250].strip()
    print(f"=== {f} ===")
    print("Removal range:", sec_start, "to", removal_end)
    print("Next element starts with:", next_content[:80].replace('\n', ' '))
