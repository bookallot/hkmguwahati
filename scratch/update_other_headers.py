import os
from page_components import MASTER_HEADER

other_pages = ['contact-us.html', 'video.html', 'sevas.html', 'services.html', 'deepotsava.html', 'books.html', 'gita-daan.html']

for op in other_pages:
    if not os.path.exists(op):
        continue
    with open(op, 'r', encoding='utf-8') as f:
        content = f.read()
    
    h_start = content.find('<header class="hkm-main-header"')
    if h_start == -1:
        h_start = content.find('<header')
    h_end = content.find('</header>') + len('</header>')

    if h_start != -1 and h_end != -1:
        topbar_start = content.rfind('<div class="top__bar"', 0, h_start)
        if topbar_start == -1:
            topbar_start = content.rfind('<div class="topbar-two-tone"', 0, h_start)
        replace_start = topbar_start if topbar_start != -1 else h_start

        updated = content[:replace_start] + MASTER_HEADER.strip() + content[h_end:]
        with open(op, 'w', encoding='utf-8') as out:
            out.write(updated)
        print(f"Updated header in: {op}")
    else:
        print(f"Header not found in {op}")
