with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
text = re.sub(r'data-seva="([^"]+)"\s+data-seva="[^"]+"', r'data-seva="\1"', text)

with open('support-education.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Cleaned duplicate data-seva!")
