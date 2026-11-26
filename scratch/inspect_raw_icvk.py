import re
from bs4 import BeautifulSoup

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    raw = f.read()

soup = BeautifulSoup(raw, 'html.parser')

print("Sidebar in raw icvk:")
for s in soup.find_all(class_=re.compile(r'sidebar|widget')):
    txt = s.text.strip()
    if 'Our Initiatives' in txt or 'Initiatives' in txt:
        print("FOUND INITIATIVES WIDGET in raw!")
        print(s.prettify()[:600])
        break

print("\nAll widgets in raw icvk:")
for w in soup.find_all(class_=re.compile(r'widget')):
    h = w.find(['h1','h2','h3','h4','h5'])
    if h:
        print("Widget title:", h.text.strip())
