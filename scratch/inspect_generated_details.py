import os
from bs4 import BeautifulSoup

def inspect_gallery_html(filename):
    print(f"\n================ {filename} ================")
    with open(filename, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    main = soup.find('main')
    if not main:
        print("No <main> found!")
        return

    # Check headings in main
    headings = [h.text.strip() for h in main.find_all(['h1', 'h2', 'h3', 'h4'])]
    print("Headings:", headings[:5])

    # Check images
    imgs = main.find_all('img')
    print(f"Total images in main: {len(imgs)}")
    for img in imgs[:4]:
        print(f"  img src: {img.get('src')}")
        print(f"  img parent: {img.parent.name} class={img.parent.get('class')}")

    # Check gallery containers
    gal_divs = main.find_all(class_=lambda c: c and ('gallery' in c or 'masonry' in c or 'grid' in c) if isinstance(c, str) else False)
    print(f"Gallery-related containers: {len(gal_divs)}")
    for g in gal_divs[:3]:
        print(f"  Tag: {g.name}, class={g.get('class')}")

inspect_gallery_html('culture-camp-2026.html')
inspect_gallery_html('govardhana-puja-2026.html')
inspect_gallery_html('varshikotsav-2026.html')
inspect_gallery_html('pure-for-cure.html')
inspect_gallery_html('annadanam-seva.html')
