import re

files = [
    'bhagavad-gita.html', 'brick-seva.html', 'chaitanya-mahaprabhu.html',
    'ekadashi-seva.html', 'hospital-feeding-seva.html', 'krishna-consciousness.html',
    'krishna.html', 'narasimha-havan-seva.html', 'nitya-sevas.html',
    'srila-prabhupada.html', 'support-construction.html', 'support-education.html',
    'yugadharma.html'
]

for f in files:
    c = open(f, encoding='utf-8').read()
    idx = c.find('id="breadcrumbs"')
    if idx != -1:
        sec_start = c.rfind('<section', 0, idx)
        sec_end = c.find('</section>', idx) + len('</section>')
        first_line = c[sec_start:c.find('>', sec_start)+1]
        data_id_match = re.search(r'data-id="([^"]+)"', first_line)
        did = data_id_match.group(1) if data_id_match else "none"
        print(f"{f}: section data-id = {did}")
        print("  Snippet:", c[sec_start:sec_start+200].replace('\n', ' '))
