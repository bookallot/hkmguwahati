import re

pages = [
    'nitya-sevas.html',
    'ekadashi-seva.html',
    'annadanam-seva.html',
    'brick-seva.html',
    'narasimha-havan-seva.html',
    'hospital-feeding-seva.html'
]

for p in pages:
    with open(p, 'r', encoding='utf-8') as f:
        text = f.read()
    main_idx = text.find('<main')
    main_end = text.find('</main>')
    main_text = text[main_idx:main_end] if main_idx != -1 and main_end != -1 else text
    btns = re.findall(r'<a[^>]+elementskit-btn[^>]*>.*?</a>', main_text, re.DOTALL | re.IGNORECASE)
    print(f"\n=== {p} ({len(btns)} btns) ===")
    for b in btns:
        print("  ", b.strip().replace('\n', ' '))
