import glob, re

html_files = glob.glob("*.html")
found = {}
for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    matches = re.findall(r'.{0,50}(?:darshan\.html|TEMPLE DARSHAN|Temple Darshan).{0,50}', content, re.IGNORECASE)
    if matches:
        found[hf] = matches

for k, v in found.items():
    print(f"File: {k} ({len(v)} matches)")
    for m in v[:3]:
        print("  -", m.strip().replace('\n', ' '))
