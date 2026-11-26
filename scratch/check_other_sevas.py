for sp in ['ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html']:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    print(f"=== {sp} ===")
    p = c.find('webxdp')
    if p != -1:
        print("webxdp at:", p)
        print(c[p-100:p+300])
    else:
        print("No webxdp")
