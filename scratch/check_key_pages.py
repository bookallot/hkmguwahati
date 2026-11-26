import re

for fn in ['index.html', 'about-us.html', 'srila-prabhupada.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        c = f.read()
    h_start = c.find('<header')
    h_end = c.find('</header>')
    header = c[h_start:h_end]
    init_count = len(re.findall(r'INITIATIVE\s*\+', header))
    gallery_count = len(re.findall(r'GALLERY\s*\+', header))
    sevas_count = len(re.findall(r'SEVAS\s*\+', header))
    has_topbar = '<div class="topbar-two-tone">' in c
    has_footer = '<footer class="footer__two' in c
    print(f"{fn:<25} | Topbar:{has_topbar} | Footer:{has_footer} | INITIATIVE={init_count}, GALLERY={gallery_count}, SEVAS={sevas_count}")
