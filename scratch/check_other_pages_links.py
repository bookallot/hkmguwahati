import re

pages = [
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
    links = re.findall(r'<a[^>]+href=[^>]+>.*?</a>', main_text, re.DOTALL | re.IGNORECASE)
    print(f"\n=== {p} ({len(links)} links in main) ===")
    for l in links[:5]:
        print("  ", l.strip().replace('\n', ' ')[:140])
