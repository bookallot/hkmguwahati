import glob, re

for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    navs = re.findall(r'<nav[^>]*>', c, re.IGNORECASE)
    print(f"{f}: {len(navs)} navs -> {navs}")
