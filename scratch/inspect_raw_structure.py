import os
from bs4 import BeautifulSoup

samples = [
    'culture-camp-2026.html', 
    'govardhana-puja-2026.html',
    'dignitaries-visit.html',
    'icvk.html',
    'pure-for-cure.html',
    'support-education.html',
    'annadanam-seva.html'
]

for sample in samples:
    path = os.path.join('scratch', 'raw_pages', sample)
    if not os.path.exists(path):
        print(f"Not found: {sample}")
        continue
    with open(path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    title = soup.find('title')
    title_text = title.text.strip() if title else 'No title'
    
    # Check main containers
    elementor = soup.find(class_=lambda c: c and 'elementor-' in c and 'elementor-page' in c if isinstance(c, str) else False)
    if not elementor:
        elementor = soup.find('div', class_='elementor')
    
    # Check page-header or breadcrumb
    page_header = soup.find(class_=lambda c: c and ('page-header' in c or 'breadcrumb' in c) if isinstance(c, str) else False)
    
    # Check main content area
    main_content = soup.find('main') or soup.find(id='main') or soup.find(class_='site-main') or soup.find('article')
    
    # Check stylesheets used
    css_links = [l['href'] for l in soup.find_all('link', rel='stylesheet') if 'href' in l.attrs]
    elementor_css = [l for l in css_links if 'elementor' in l]
    
    print(f"\n==========================================")
    print(f"File: {sample}")
    print(f"Title: {title_text}")
    print(f"Main content tag: {main_content.name if main_content else 'None'} classes: {main_content.get('class') if main_content else ''}")
    print(f"Elementor CSS links count: {len(elementor_css)}")
    for ec in elementor_css[:3]:
        print(f"  - {ec}")
    
    # Look at child sections inside main or elementor
    target = main_content or soup
    sections = target.find_all('section')
    print(f"Total sections: {len(sections)}")
    for i, sec in enumerate(sections[:5]):
        sec_class = " ".join(sec.get('class', []))
        sec_h = sec.find(['h1', 'h2', 'h3', 'h4'])
        h_text = sec_h.text.strip().replace('\n', ' ') if sec_h else 'No heading'
        print(f"  Sec {i}: class='{sec_class[:60]}' | Heading: {h_text[:60]}")
