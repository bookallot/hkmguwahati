import os

files = [f for f in os.listdir('.') if f.endswith('.html')]
found = []
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'webxdp-form' in c or 'webxdp-choose-donation' in c:
        found.append(f)
print("Files with webxdp-form in body:", found)
