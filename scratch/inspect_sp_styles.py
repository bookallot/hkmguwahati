with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    sp_html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(sp_html, 'html.parser')

styles = soup.find_all('style')
print(f"Total <style> blocks in srila-prabhupada.html: {len(styles)}")
for i, s in enumerate(styles):
    print(f"Style {i} length: {len(s.text)}")
    lines = s.text.strip().split('\n')
    print(f"  First 3 lines: {lines[:3]}")
