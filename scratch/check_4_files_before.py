for f in ['ekadashi-seva.html', 'index.html', 'nitya-sevas.html', 'support-education.html']:
    with open(f, 'r', encoding='utf-8') as fp:
        t = fp.read()
    s = t.find('<div class="modal fade" id="liveDonationModal"')
    print(f"=== {f} ===")
    print(t[s-100:s])
