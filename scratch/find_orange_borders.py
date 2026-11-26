import os, glob, re

for f in glob.glob('elementor/css/*.css'):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        s = fp.read()
    if '#FF9930' in s:
        matches = re.findall(r'(\.elementor-element-[a-zA-Z0-9]+[^\{]*\{[^\}]*#FF9930[^\}]*\})', s)
        print(f"{f}: {len(matches)} matches")
        for m in matches:
            print("  ", m)
