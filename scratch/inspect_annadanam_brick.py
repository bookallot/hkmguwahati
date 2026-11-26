files = ['annadanam-seva.html', 'brick-seva.html']
import re

for f in files:
    c = open(f, encoding='utf-8').read()
    m = re.findall(r'<div class="team__area-title[^"]*"[^>]*>[\s\S]*?</div>', c)
    print(f"=== {f} ===")
    for item in m:
        print(" ", item.replace('\n', ' '))
