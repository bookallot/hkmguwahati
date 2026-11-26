import os
from bs4 import BeautifulSoup

existing_pages = [
    'index.html',
    'about-us.html',
    'srila-prabhupada.html',
    'krishna.html',
    'yugadharma.html',
    'bhagavad-gita.html',
    'chaitanya-mahaprabhu.html',
    'krishna-consciousness.html'
]

for p in existing_pages:
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        nav = soup.find('ul', class_='hkm-nav-menu')
        topbar = soup.find('div', class_='topbar-two-tone')
        header = soup.find('header', class_='hkm-main-header')
        print(f"{p}: Has topbar={bool(topbar)}, Has header={bool(header)}, Has nav={bool(nav)}")
    else:
        print(f"{p}: NOT FOUND")
