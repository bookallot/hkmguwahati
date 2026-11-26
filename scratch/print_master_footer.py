with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    c = f.read()

import re
m = re.search(r'MASTER_FOOTER\s*=\s*r?[\'"]{3}([\s\S]*?)[\'"]{3}', c)
if m:
    footer = m.group(1)
    print("MASTER_FOOTER length:", len(footer))
    # print first 1500 chars
    print(footer[:1500])
