import re

pages = [
    'annadanam-seva.html',
    'brick-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'support-construction.html'
]

for p in pages:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    # search for any <a> or <button> containing "Donate"
    btns = re.findall(r'<a[^>]*>[\s\S]*?Donate[\s\S]*?</a>', c, re.I)
    print(f"=== {p} ({len(btns)} buttons) ===")
    for b in btns:
        print("  ", b.strip()[:150].replace('\n', ' '))
