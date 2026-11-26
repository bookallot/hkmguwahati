from bs4 import BeautifulSoup

with open('scratch/raw_pages/culture-camp-2026.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

elem = soup.find('div', class_='elementor')
for widget in elem.find_all(class_=lambda c: c and 'elementor-widget' in c):
    print("Widget:", widget.get('class'))
    # Show inner tags
    for child in widget.children:
        if hasattr(child, 'name') and child.name:
            print("   Child:", child.name, child.get('class'))
