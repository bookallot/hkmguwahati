with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    sp_html = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    idx_html = f.read()

print("srila-prabhupada.html length:", len(sp_html))
print("index.html length:", len(idx_html))

# Let's see what stylesheets are linked in srila-prabhupada.html vs index.html
from bs4 import BeautifulSoup

sp_soup = BeautifulSoup(sp_html, 'html.parser')
idx_soup = BeautifulSoup(idx_html, 'html.parser')

print("\n--- srila-prabhupada.html CSS links ---")
for l in sp_soup.find_all('link', rel='stylesheet'):
    print(l.get('href'))

print("\n--- index.html CSS links ---")
for l in idx_soup.find_all('link', rel='stylesheet'):
    print(l.get('href'))
