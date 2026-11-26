with open('donate.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
btns = re.findall(r'<a[^>]*>[\s\S]*?(?:Donate|Pay)[\s\S]*?</a>', c, re.I)
for b in btns:
    print("donate.html btn:", b.strip()[:100].replace('\n', ' '))
