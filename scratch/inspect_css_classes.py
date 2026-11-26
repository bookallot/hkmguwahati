with open('scratch/user_srila_prabhupada_input.txt', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('; CSS:')
css_text = text[pos:]

import re
matches = re.findall(r':where\(\.([a-zA-Z0-9_-]+)\)', css_text)
print("Total :where classes:", len(matches))
print("Sample:", matches[:20])

for cls in ['sp-e110', 'sp-e111', 'sp-e112', 'sp-e115', 'sp-e181', 'sp-e185', 'sp-e186', 'sp-e187']:
    m = re.search(r':where\(\.' + cls + r'\)\s*\{([^}]+)\}', css_text)
    if m:
        # extract color, font-size, background
        props = [line.strip() for line in m.group(1).split(';') if any(k in line for k in ['color', 'font', 'background', 'transform', 'padding', 'margin'])]
        print(f"{cls} -> {'; '.join(props[:6])}")
