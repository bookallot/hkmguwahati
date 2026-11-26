sevas_files = [
    'annadanam-seva.html', 'brick-seva.html', 'ekadashi-seva.html',
    'hospital-feeding-seva.html', 'narasimha-havan-seva.html', 'nitya-sevas.html',
    'support-construction.html', 'support-education.html'
]

import re

for f in sevas_files:
    c = open(f, encoding='utf-8').read()
    print(f"=== {f} ===")
    has_webxdp = 'webxdp' in c
    has_ff = 'fluentform' in c
    has_only_one = 'Only One Donation' in c
    has_terms = 'Terms &amp; Conditions Apply' in c
    print(f"  webxdp: {has_webxdp}, terms: {has_terms}")
