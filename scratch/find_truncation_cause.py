from bs4 import BeautifulSoup
import re

with open('pure-for-cure.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

content_area = soup.find('div', class_='hkm-initiative-content-area')
if content_area:
    print("Classes in content_area:", [c.get('class') for c in content_area.find_all(class_=True)])
    # Check styles
    for tag in content_area.find_all(style=True):
        print(f"Style on {tag.name}: {tag.get('style')}")
