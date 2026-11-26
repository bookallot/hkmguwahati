import os, re

files = [f for f in os.listdir('.') if f.endswith('.html')]
found_buttons = {}

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    btns = re.findall(r'<a[^>]*>[\s\S]*?(?:Donate Now|Donate Online)[\s\S]*?</a>', c, re.I)
    if btns:
        found_buttons[f] = [b.strip()[:100].replace('\n', ' ') for b in btns]

print(f"Files with Donate buttons: {len(found_buttons)}")
for f, blist in found_buttons.items():
    print(f"  {f}: {len(blist)} buttons")
