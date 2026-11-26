from bs4 import BeautifulSoup
import re

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

el = soup.find(string=re.compile(r'Sneak', re.IGNORECASE))
section = el.find_parent('section') or el.find_parent(class_=re.compile(r'elementor-section'))

# Print following sections
for s in section.find_next_siblings():
    imgs = s.find_all('img')
    print("Sibling:", s.name, s.get('class'), "imgs:", len(imgs))
    for img in imgs[:5]:
        print("   ", img.get('src') or img.get('data-image'))
