import os
from bs4 import BeautifulSoup

test_pages = [
    'culture-camp-2026.html',
    'govardhana-puja-2026.html',
    'dignitaries-visit.html',
    'varshikotsav-2026.html',
    'pure-for-cure.html',
    'annadanam-seva.html'
]

for p in test_pages:
    with open(p, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    # Check for any corrupted urls
    html_text = str(soup)
    has_corrupt = 'wp-content.html' in html_text
    
    main = soup.find('main')
    imgs = main.find_all('img') if main else []
    srcs = [img.get('src') for img in imgs]
    
    valid_https = [s for s in srcs if s and s.startswith('https://hkmguwahati.org/wp-content/')]
    
    print(f"\n{p}:")
    print(f"  Corrupt 'wp-content.html': {has_corrupt}")
    print(f"  Total images in main: {len(imgs)}")
    print(f"  Valid remote images: {len(valid_https)}")
    if srcs:
        print(f"  Sample 1: {srcs[0]}")
        if len(srcs) > 1:
            print(f"  Sample 2: {srcs[1]}")
