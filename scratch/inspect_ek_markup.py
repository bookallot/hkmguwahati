with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
matches = re.findall(r'<div class="elementor-widget-container">[\s\S]*?elementskit-btn[\s\S]*?</div>', c)
for m in matches[:2]:
    print("MATCH:\n", m)
