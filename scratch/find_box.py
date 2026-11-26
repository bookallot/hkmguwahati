with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'.{0,100}(?:Donation|80G|Exempt|Terms & Conditions|Per Page).{0,100}', text, re.I)
for m in matches[:10]:
    print("MATCH:", m.strip())
