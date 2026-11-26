with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<div[^>]*border:[^>]*>.*?</div>', text, re.DOTALL)
print(f'Border boxes in support-education.html: {len(matches)}')
for m in matches[:5]:
    print(' ', m[:120])
