import re, os, urllib.parse

with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check local files (src="..." and href="...")
assets = re.findall(r'(?:src|href)=["\']([^"\']+)["\']', html)
missing = []
for a in assets:
    # skip external, anchors, mailto, tel
    if a.startswith(('http:', 'https:', '#', 'mailto:', 'tel:')) or a == '':
        continue
    # clean query / hash
    clean_path = a.split('?')[0].split('#')[0]
    if clean_path and not os.path.exists(clean_path):
        missing.append(a)

print(f"Total asset links checked: {len(assets)}")
if missing:
    print(f"Missing local assets ({len(missing)}):", missing)
else:
    print("Zero missing local assets! All references exist.")
