with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

nav = soup.find('ul', class_='hkm-nav-menu')
if nav:
    print("Found hkm-nav-menu!")
    for li in nav.find_all('li', recursive=False):
        a = li.find('a')
        print(f"Top item: {a.text.strip()} -> href={a.get('href')}")
        sub = li.find('ul', class_='hkm-submenu')
        if sub:
            for sub_li in sub.find_all('li', recursive=False):
                sub_a = sub_li.find('a')
                print(f"  Sub: {sub_a.text.strip()} -> href={sub_a.get('href')}")
                flyout = sub_li.find('ul', class_='hkm-submenu-flyout')
                if flyout:
                    for f_li in flyout.find_all('li'):
                        f_a = f_li.find('a')
                        print(f"    Flyout: {f_a.text.strip()} -> href={f_a.get('href')}")
