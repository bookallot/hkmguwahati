import glob, re

files = glob.glob('*.html')
matches = []
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    for m in re.finditer(r'100%\s*(?:Tax\s*Exemption|Tax\s*Exempted)', content, re.IGNORECASE):
        start = max(0, m.start() - 60)
        end = min(len(content), m.end() + 100)
        matches.append((f, content[start:end].replace('\n', ' ')))

print(f"Total matches of '100% Tax Exemption/Exempted': {len(matches)}")
for f, snippet in matches[:15]:
    print(f"{f}: {snippet}")
