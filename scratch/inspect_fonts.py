with open('css/style.css', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'body\s*\{[^}]+\}', text)
print("Body rules in style.css:")
for m in matches:
    print(m)

font_rules = re.findall(r'(font-family:[^;]+;)', text)
print(f"Total font-family declarations in style.css: {len(font_rules)}")
from collections import Counter
print("Common font-families:", Counter(font_rules).most_common(10))
