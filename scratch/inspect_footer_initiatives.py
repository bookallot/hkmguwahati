with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    c = f.read()

import re
matches = re.findall(r'.{0,100}Explore Our Social & Spiritual Initiatives.{0,200}', c, re.DOTALL)
print("Matches in page_components.py:", len(matches))
for m in matches:
    print(m)
