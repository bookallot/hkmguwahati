for p in ['nitya-sevas.html', 'ekadashi-seva.html']:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    import re
    m = re.findall(r'openHkmDonationModal\([^)]+\)', c)
    print(p, m)
