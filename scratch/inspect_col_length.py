import os
from bs4 import BeautifulSoup

init_pages = [
    'pure-for-cure.html',
    'krishna-aashraya.html',
    'gokul-school.html',
    'icvk.html',
    'spiritual-tours.html',
    'youth-empowerment-club.html'
]

raw_dir = os.path.join('scratch', 'raw_pages')

for fn in init_pages:
    p = os.path.join(raw_dir, fn)
    with open(p, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    col = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    if not col:
        continue
    
    # Remove script, style, header, footer
    for t in col.find_all(['script', 'style', 'header', 'footer']):
        t.decompose()
        
    print(f"=== {fn} ===")
    print("Length of col-lg-8 html:", len(str(col)))
