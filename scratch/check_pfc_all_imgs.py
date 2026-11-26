from bs4 import BeautifulSoup

with open('scratch/raw_pages/pure-for-cure.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

imgs = soup.find_all('img')
print("All images in raw pure-for-cure:")
for img in imgs:
    src = img.get('src') or img.get('data-image')
    if src:
        print(" ", src)
