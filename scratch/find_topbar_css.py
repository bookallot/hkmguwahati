with open('css/style.css', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'/\* ==+.*?Topbar.*?\*/[\s\S]*?(?=\n/\* ==+)', text, re.IGNORECASE)
if m:
    print(m.group(0))
else:
    # search where .top__bar starts
    idx = text.find('.top__bar, .topbar-two-tone')
    print(text[idx:idx+1200])
