with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

main = soup.find('main') or soup
sections = soup.find_all('section')
print(f"Total sections in index.html: {len(sections)}")
for i, s in enumerate(sections[:6]):
    s_class = s.get('class')
    s_id = s.get('id')
    h = s.find(['h1', 'h2', 'h3'])
    h_text = h.text.strip().replace('\n', ' ') if h else 'No heading'
    links = [(a.text.strip().replace('\n', ' '), a.get('href')) for a in s.find_all('a')]
    print(f"Sec {i}: class={s_class} id={s_id} | H: {h_text[:50]} | Links: {links[:3]}")
