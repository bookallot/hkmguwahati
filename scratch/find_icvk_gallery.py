from bs4 import BeautifulSoup

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

# Find where the gallery images are in raw icvk
gallery_elements = soup.find_all(class_=lambda c: c and ('gallery' in c.lower() or 'sneak' in c.lower() or 'image' in c.lower()))
print(f"Found {len(gallery_elements)} elements")

for el in soup.find_all(['div', 'section']):
    txt = el.get_text()
    if 'Sneak Peeks' in txt:
        print("FOUND SNEAK PEEKS SECTION:")
        print(el.name, el.get('class'))
        imgs = el.find_all('img')
        print(f"Number of imgs inside: {len(imgs)}")
        for img in imgs[:5]:
            print("  Img:", img.get('src'))
        break
