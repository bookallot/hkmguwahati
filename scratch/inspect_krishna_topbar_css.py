with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
matches = re.findall(r'(\.top__bar[^{]*\{[^}]+\})', html)
print(f"Total .top__bar rules in scratch/krishna.html: {len(matches)}")
for m in matches[:10]:
    print(m)
