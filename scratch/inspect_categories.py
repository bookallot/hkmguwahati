import os
from bs4 import BeautifulSoup

def inspect_page(name):
    path = os.path.join('scratch', 'raw_pages', name)
    with open(path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Remove header, nav, footer, scripts, styles
    for s in soup(['header', 'footer', 'nav', 'script', 'style', 'noscript']):
        s.decompose()
        
    main = soup.find('main') or soup.find(id='content') or soup.find('article') or soup.body
    
    print(f"\n==================== {name} ====================")
    headings = main.find_all(['h1', 'h2', 'h3', 'h4'])
    print("Headings:")
    for h in headings[:8]:
        print(f"  [{h.name}] {h.text.strip()[:80]}")
        
    paragraphs = main.find_all('p')
    print(f"Paragraphs count: {len(paragraphs)}")
    for p in paragraphs[:3]:
        print(f"  P: {p.text.strip()[:100]}...")
        
    images = main.find_all('img')
    print(f"Images count: {len(images)}")
    for img in images[:5]:
        print(f"  IMG: {img.get('src')}")

inspect_page('culture-camp-2026.html')
inspect_page('govardhana-puja-2026.html')
inspect_page('dignitaries-visit.html')
inspect_page('pure-for-cure.html')
inspect_page('annadanam-seva.html')
