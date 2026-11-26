for fp in ['support-education.html', 'ekadashi-seva.html', 'nitya-sevas.html']:
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()
    import re
    btns = re.findall(r'<a[^>]*class=[\x22\x27][^\x22\x27]*elementskit-btn[^\x22\x27]*[\x22\x27][^>]*>', c)
    print(fp, len(btns))
    for b in btns[:2]:
        print(' ', b)
