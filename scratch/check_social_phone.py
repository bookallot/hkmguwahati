import glob
import re

print("=== Checking Social Media and Phone across all HTML files ===")
all_social = set()
all_phone = set()

for fname in sorted(glob.glob('*.html')):
    with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()
    
    # Social links
    for m in re.finditer(r'href=["\']([^"\']*(?:facebook|instagram|youtube|twitter|x\.com)[^"\']*)["\']', c, re.I):
        all_social.add(m.group(1))
    
    # Phone
    for m in re.finditer(r'([^"\'<>\n]*(?:94350|7099039770|9678007305)[^"\'<>\n]*)', c):
        all_phone.add(m.group(1).strip())

print("Found Social URLs:")
for s in sorted(all_social):
    print(" ", s)

print("\nFound Phone occurrences:")
for p in sorted(all_phone):
    print(" ", p)
