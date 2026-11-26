with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    sp_html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(sp_html, 'html.parser')
style = soup.find('style').text

print("--- STYLE SUMMARY ---")
import re
selectors = re.findall(r'([^{]+)\{', style)
for s in selectors[:40]:
    s_clean = s.strip().replace('\n', ' ')
    if s_clean and not s_clean.startswith('@'):
        print(s_clean[:60])
