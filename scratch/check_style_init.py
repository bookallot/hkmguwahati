with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = re.findall(r'[^{}]+hkm-initiative[^{}]*\{[^{}]*\}', css)
print("Found in style.css:", len(matches))
for m in matches:
    print(m)
