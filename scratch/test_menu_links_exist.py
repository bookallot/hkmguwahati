import re
import os

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Extract the header menu
header_match = re.search(r'<header class="hkm-main-header">([\s\S]*?)</header>', c)
if not header_match:
    print("Could not find header in index.html")
    exit(1)

links = re.findall(r'href="([^"#]+)"', header_match.group(1))
missing = []
valid = []
for l in set(links):
    if l.startswith('http') or l.startswith('mailto:') or l.startswith('tel:'):
        continue
    if not os.path.exists(l):
        missing.append(l)
    else:
        valid.append(l)

print(f"Total unique internal links in master menu: {len(valid) + len(missing)}")
print(f"Valid files on disk: {len(valid)}")
if missing:
    print("Missing files:", missing)
else:
    print("ALL menu links resolve to existing local HTML files!")
