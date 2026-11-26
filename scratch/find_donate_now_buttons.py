import glob, re

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        c = file.read()
    matches = re.findall(r'<([^>]+)>[\s\r\n]*Donate Now[\s\r\n]*<', c, re.IGNORECASE)
    if matches:
        print(f"{f}: {len(matches)} Donate Now elements")
        for m in matches[:3]:
            print("  ", m.strip()[:120])
