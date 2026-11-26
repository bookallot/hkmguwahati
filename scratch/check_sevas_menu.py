with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'Sevas[\s\S]*?</ul>', text)
if m:
    print(m.group(0))
