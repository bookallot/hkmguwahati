import os
import re
from bs4 import BeautifulSoup

with open('icvk.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

main = soup.find('main')
if main:
    print("Main children tags:", [c.name for c in main.children if c.name])
    
# Let's inspect raw_pages to see what raw icvk had
raw_path = os.path.join('scratch', 'raw_pages', 'icvk.html')
if os.path.exists(raw_path):
    print("raw_pages/icvk.html exists, size:", os.path.getsize(raw_path))
else:
    print("raw_pages/icvk.html does NOT exist")
