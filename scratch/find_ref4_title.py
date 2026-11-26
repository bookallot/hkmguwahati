import glob, re

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    if '100% Tax Exemption Under Section 80G' in content:
        print(f"Found in {f}")
