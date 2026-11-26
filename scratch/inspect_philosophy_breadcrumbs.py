import re

files = [
    'bhagavad-gita.html', 'chaitanya-mahaprabhu.html', 'krishna-consciousness.html',
    'krishna.html', 'srila-prabhupada.html', 'yugadharma.html'
]

for f in files:
    c = open(f, encoding='utf-8').read()
    idx = c.find('id="breadcrumbs"')
    print(f"{f}:")
    print(c[max(0, idx-200):min(len(c), idx+300)])
