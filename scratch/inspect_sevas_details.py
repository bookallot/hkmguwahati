import os
from bs4 import BeautifulSoup

seva_pages = [
    'annadanam-seva.html',
    'support-education.html',
    'hospital-feeding-seva.html',
    'brick-seva.html',
    'narasimha-havan-seva.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'support-construction.html'
]

raw_dir = os.path.join('scratch', 'raw_pages')

for s in seva_pages:
    with open(os.path.join(raw_dir, s), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Check form
    forms = soup.find_all('form')
    # Check donation packages or tables
    tables = soup.find_all('table')
    # Check pricing or amounts
    text = soup.get_text()
    amounts = [w for w in text.split() if '₹' in w or 'Rs' in w or '/-' in w]
    print(f"\n{s}:")
    print(f"  Forms: {len(forms)} | Tables: {len(tables)} | Price mentions: {amounts[:6]}")
