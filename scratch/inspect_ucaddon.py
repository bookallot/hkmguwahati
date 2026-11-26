from bs4 import BeautifulSoup

with open('scratch/raw_pages/culture-camp-2026.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

widget = soup.find(class_='elementor-widget-ucaddon_uc_compact_image_theme')
if widget:
    print(widget.prettify()[:1500])
