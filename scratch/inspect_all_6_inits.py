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

for filename in init_pages:
    path = os.path.join(raw_dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    sidebar = soup.find(class_='all__sidebar')
    col_content = soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    elementor = soup.find('div', class_=lambda c: c and 'elementor-section-wrap' in str(c))
    
    print(f"=== {filename} ===")
    print("Has sidebar:", bool(sidebar))
    print("Has col-lg-8:", bool(col_content))
    if col_content:
        imgs = col_content.find_all('img')
        print(f"Images in col-lg-8: {len(imgs)}")
        # Check headings
        headings = [h.text.strip() for h in col_content.find_all(['h1', 'h2', 'h3', 'h4', 'h5'])]
        print("Headings:", headings[:4])
