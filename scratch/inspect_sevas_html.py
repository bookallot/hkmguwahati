with open('sevas.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
print("sevas.html length:", len(c))
headers = re.findall(r'<h[1-4][^>]*>[\s\S]*?</h[1-4]>', c)
for h in headers[:12]:
    print(" ", " ".join(h.split()))
