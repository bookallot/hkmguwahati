import glob, re

css_files = glob.glob('css/*.css') + ['ekadashi-seva.html', 'support-education.html']
for cf in css_files:
    with open(cf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    matches = re.findall(r'[^{}]*sevas-breadcrumb[^{}]*\{[^}]*\}', content)
    if matches:
        print(f"=== {cf} ===")
        for m in matches:
            print(m.strip())
