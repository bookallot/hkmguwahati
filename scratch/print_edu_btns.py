with open('support-education.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
btns = re.findall(r'<a class="elementskit-btn whitespace--normal"[^>]*>[\s\S]*?</a>', c)
for b in btns:
    print(b)
