import re

with open('contact-us.html', 'r', encoding='utf-8') as f:
    c = f.read()

h_start = c.find('<header')
h_end = c.find('</header>')
header = c[h_start:h_end]
init_count = len(re.findall(r'INITIATIVE\s*\+', header))
gallery_count = len(re.findall(r'GALLERY\s*\+', header))
sevas_count = len(re.findall(r'SEVAS\s*\+', header))
print(f"contact-us.html header: INITIATIVE={init_count}, GALLERY={gallery_count}, SEVAS={sevas_count}")
