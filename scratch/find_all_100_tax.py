import glob, re

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    for m in re.finditer(r'100%\s*(?:Tax|tax)', content):
        start = max(0, m.start() - 40)
        end = min(len(content), m.end() + 60)
        print(f"{f}: {content[start:end].replace(chr(10), ' ')}")
