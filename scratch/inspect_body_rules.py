with open('css/style.css', encoding='utf-8') as f:
    text = f.read()

import re
for m in re.finditer(r'([^{}]*body[^{}]*\{[^}]+\})', text):
    print("---")
    print(m.group(0))
