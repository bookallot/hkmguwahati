with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

for kw in ['Participate in', 'wholesome meals', 'Annadanam Seva', 'slide-annadanam']:
    for m in re.finditer(kw, text, re.IGNORECASE):
        pos = m.start()
        print(f"Keyword '{kw}' at line {text[:pos].count(chr(10))+1}:")
        print(text[pos-100:pos+250].strip().replace(chr(10), ' '))
        print("-" * 50)
