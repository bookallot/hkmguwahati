import re

pages = [
    'nitya-sevas.html',
    'ekadashi-seva.html',
    'annadanam-seva.html',
    'brick-seva.html',
    'narasimha-havan-seva.html',
    'hospital-feeding-seva.html',
    'support-education.html'
]

for p in pages:
    with open(p, 'r', encoding='utf-8') as f:
        text = f.read()
    btns = re.findall(r'<a[^>]+(?:donate|btn)[^>]*>.*?</a>', text, re.IGNORECASE)
    donate_btns = [b for b in btns if 'donate' in b.lower() and 'hkm-donate-orange-btn' not in b and 'top__bar' not in b]
    print(f"\n=== {p} ({len(donate_btns)} donate card/cta buttons) ===")
    for b in donate_btns[:5]:
        print("  ", b.strip()[:150])
