from bs4 import BeautifulSoup

with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

topbar = soup.find(class_=lambda c: c and 'top__bar' in c if isinstance(c, str) else False)
if topbar:
    print("Found top__bar in scratch/krishna.html:")
    print(topbar.prettify())
else:
    print("Not found in krishna.html")
