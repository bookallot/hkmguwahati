import re

for sp in ['ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html']:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    buttons = re.findall(r'<a[^>]*class=["\'][^"\']*(?:btn|donate)[^"\']*["\'][^>]*>.*?</a>', c, re.I | re.DOTALL)
    print(f"=== {sp} Buttons ({len(buttons)}) ===")
    for b in buttons[:5]:
        print("  ", b.strip()[:100])
