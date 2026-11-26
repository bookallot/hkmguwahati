with open('css/style.css', encoding='utf-8') as f:
    text = f.read()

import re
root_match = re.search(r':root\s*\{[^}]+\}', text)
if root_match:
    print("style.css :root:\n", root_match.group(0))

with open('css/conbix-style.css', encoding='utf-8') as f:
    text2 = f.read()

root_match2 = re.search(r':root\s*\{[^}]+\}', text2)
if root_match2:
    print("conbix-style.css :root:\n", root_match2.group(0))
