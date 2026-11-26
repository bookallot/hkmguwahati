import os
import re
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
    
    col8 = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    if not col8:
        print(f"ERROR: No col-lg-8 in {fn}")
        continue
    
    # Remove scripts, styles, old unite galleries or elementor galleries
    for tag in col8.find_all(['script', 'style', 'header', 'footer']):
        tag.decompose()
    for g in col8.find_all(class_=re.compile(r'elementor-widget-stratum-masonry-gallery|stratum-masonry-gallery|gallery|unite', re.IGNORECASE)):
        g.decompose()
        
    html = str(col8)
    
    # Replace links
    html = re.sub(r'https?://hkmguwahati\.org/([a-zA-Z0-9\-_]+)/?', r'\1.html', html)
    html = html.replace('https://hkmguwahati.org/', 'index.html')
    html = html.replace('http://hkmguwahati.org/', 'index.html')
    html = html.replace('.html.html', '.html')
    
    print(f"SUCCESS: {fn:<30} clean content length: {len(html)}")
