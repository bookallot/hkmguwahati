import glob, re

for f in ['css/conbix-style.css', 'css/style.css']:
    c = open(f, encoding='utf-8').read()
    print(f"=== {f} ===")
    matches = re.findall(r'(\.subtitle[^{]*\{[^}]+\})', c)
    for m in matches:
        print(m)
