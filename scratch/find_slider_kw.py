with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

for kw in ['deepotsava', 'damodara', 'karthika', 'swiper-slide', 'carousel-item']:
    matches = [m.start() for m in re.finditer(kw, text, re.IGNORECASE)]
    print(f"Keyword '{kw}': {len(matches)} matches")
    for pos in matches[:3]:
        print(f"  Line {text[:pos].count(chr(10))+1}: {text[pos-50:pos+100].strip().replace(chr(10), ' ')}")
