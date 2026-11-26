for fname in ['ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html']:
    print(f"=== {fname} ===")
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    import re
    matches = re.findall(r'<a class="elementskit-btn whitespace--normal"[^>]*>[\s\S]*?</a>', c)
    for m in matches:
        print("  ", m.strip()[:160].replace('\n', ' '))
