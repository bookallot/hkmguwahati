with open('css/style.css', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.findall(r'([^}\n]*modal[^}\n]*\{[^}]*\})', text, re.IGNORECASE)
for r in m:
    print(r.strip())
