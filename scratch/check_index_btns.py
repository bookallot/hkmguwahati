with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<a[^>]*class=[\x22\x27][^\x22\x27]*btn-seva[^\x22\x27]*[\x22\x27][^>]*>.*?</a>', text)
print(f'btn-seva in index.html: {len(matches)}')
for m in matches:
    print(' ', m)
