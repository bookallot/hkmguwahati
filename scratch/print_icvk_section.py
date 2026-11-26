from bs4 import BeautifulSoup
import re

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

el = soup.find(string=re.compile(r'Sneak', re.IGNORECASE))
section = el.find_parent('section') or el.find_parent(class_=re.compile(r'elementor-section'))
if section:
    print("Found section:", section.get('class'))
    imgs = section.find_all('img')
    print("Images count:", len(imgs))
    for img in imgs:
        src = img.get('src') or img.get('data-image')
        alt = img.get('alt')
        print(f"  {src} | alt: {alt}")
else:
    print("No section parent")
