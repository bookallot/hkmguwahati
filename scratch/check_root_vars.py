with open('css/conbix-style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
root_match = re.search(r':root\s*\{([^}]+)\}', css)
if root_match:
    print(root_match.group(0))
else:
    print("No :root found in conbix-style.css")
