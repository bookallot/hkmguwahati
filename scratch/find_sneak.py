from bs4 import BeautifulSoup
import re

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

for el in soup.find_all(text=re.compile(r'Sneak', re.IGNORECASE)):
    print("Found text in:", el.parent.name, el.parent.get('class'))
    print("Text:", el.strip()[:100])
    p = el.parent
    for _ in range(5):
        if p:
            print("  ancestor:", p.name, p.get('class'), "id:", p.get('id'))
            p = p.parent
