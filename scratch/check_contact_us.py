with open('contact-us.html', 'r', encoding='utf-8') as f:
    c = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(c, 'html.parser')

has_hkm_header = bool(soup.find('header', class_='hkm-main-header'))
has_topbar = bool(soup.find('div', class_='topbar-two-tone'))
has_footer = bool(soup.find('footer', class_='footer__two'))

print("contact-us.html: Header:", has_hkm_header, "Topbar:", has_topbar, "Footer:", has_footer)
