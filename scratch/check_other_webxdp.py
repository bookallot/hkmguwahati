import os
import re

files = ['about-us.html', 'about.html', 'bhagavad-gita.html', 'chaitanya-mahaprabhu.html', 'krishna-consciousness.html', 'krishna.html', 'srila-prabhupada.html', 'yugadharma.html']

for f in files:
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as fp:
            c = fp.read()
        # count occurrences of webxdp
        cnt = c.count('webxdp')
        # check if in body
        in_body = 'webxdp' in c[c.find('<body'):] if '<body' in c else False
        print(f"{f}: occurrences={cnt}, in_body={in_body}")
        if in_body:
            # find where
            pos = c.find('webxdp', c.find('<body'))
            print("  snippet:", c[pos-50:pos+150])
