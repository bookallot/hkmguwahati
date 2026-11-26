import re

for fname in ['ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html']:
    print(f"=== {fname} ===")
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    for m in re.finditer(r'<a class="elementskit-btn whitespace--normal"[^>]*>[\s\S]*?</a>', c):
        print("  Match at pos:", m.start())
        print("  ", m.group(0).strip()[:100])
