with open('css/all.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = re.findall(r'[^{}]*f324[^{}]*\{[^{}]*\}', css)
print("Found f324 in all.css:", len(matches))
for m in matches:
    print(m)

# Also check fa-window-close or square
matches2 = re.findall(r'\.fa-[a-zA-Z0-9\-]*close[^{}]*\{[^{}]*\}', css)
for m in matches2:
    print(m)
