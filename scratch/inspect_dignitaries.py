from bs4 import BeautifulSoup

with open('scratch/raw_pages/dignitaries-visit.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

hidden_containers = soup.find_all(style=lambda s: s and 'display:none' in s.replace(' ', '') if isinstance(s, str) else False)
print(f"Dignitaries hidden containers: {len(hidden_containers)}")
for c in hidden_containers[:3]:
    print("Tag:", c.name, "id:", c.get('id'), "class:", c.get('class'))
    imgs = c.find_all('img')
    print(f"  imgs count: {len(imgs)}")
    if imgs:
        print(f"  sample img: {imgs[0].get('src')}")
