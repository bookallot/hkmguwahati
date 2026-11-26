import glob

matches = []
for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'Explore Our Social & Spiritual Initiatives' in c or 'hkm-initiatives-section' in c:
        matches.append(f)

print(f"Files with initiatives section: {len(matches)}")
for m in matches:
    print(" -", m)
