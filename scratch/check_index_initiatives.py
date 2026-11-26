with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
matches = re.findall(r'.{0,100}Initiative.{0,200}', c, re.IGNORECASE)
print("Matches in index.html:", len(matches))
for m in matches[:5]:
    print(" ", m.strip())
