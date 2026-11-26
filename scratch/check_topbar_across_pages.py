import glob, re

pages_without_topbar = []
pages_with_topbar = []

for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'class="top__bar"' in c or 'topbar-two-tone' in c:
        pages_with_topbar.append(f)
    else:
        pages_without_topbar.append(f)

print(f"Pages with topbar: {len(pages_with_topbar)}")
print(f"Pages without topbar: {len(pages_without_topbar)}")
for p in pages_without_topbar:
    print(" -", p)
