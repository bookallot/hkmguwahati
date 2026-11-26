with open('css/conbix-style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = re.findall(r'[^{}]+(?:service-single|elementor-widget-text-editor)[^{}]*\{[^{}]*\}', css)
print("Found in conbix-style.css:", len(matches))
for m in matches[:10]:
    print(m)
