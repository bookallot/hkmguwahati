from bs4 import BeautifulSoup
import re

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

section = soup.find('section', class_='elementor-element-5b230879')
if section:
    print(section.prettify()[:1500])
