# Let's inspect index.html navigation and inspect why someone opening index.html would not see the dropdowns
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

nav = soup.find('ul', class_='hkm-nav-menu')
print("Top links:")
for li in nav.find_all('li', recursive=False):
    a = li.find('a')
    print(" ", a.text.strip(), "attrs:", a.attrs)

# Check all scripts included in index.html
scripts = [s.get('src') for s in soup.find_all('script') if s.get('src')]
print("\nScripts in index.html:")
for s in scripts:
    print(" ", s)
