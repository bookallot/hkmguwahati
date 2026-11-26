with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

nav = soup.find('ul', class_='hkm-nav-menu')
print(nav.prettify())
