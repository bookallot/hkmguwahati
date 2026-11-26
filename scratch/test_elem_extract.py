import os
from bs4 import BeautifulSoup

def inspect_elementor_container(filename):
    path = os.path.join('scratch', 'raw_pages', filename)
    with open(path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
        
    elem = soup.find('div', class_=lambda c: c and 'elementor' in c and ('elementor-type-wp-page' in c or 'elementor-type-page' in c or 'elementor-page' in c) if isinstance(c, str) else False)
    if not elem:
        elem = soup.find('div', class_='elementor')
        
    print(f"\n--- {filename} ---")
    if elem:
        print(f"Found elementor div! Tag: {elem.name}, classes: {elem.get('class')}")
        print(f"Number of sections: {len(elem.find_all('section'))}")
        print(f"Length of inner HTML: {len(str(elem))}")
    else:
        print("Elementor div NOT found!")

inspect_elementor_container('culture-camp-2026.html')
inspect_elementor_container('annadanam-seva.html')
inspect_elementor_container('support-education.html')
inspect_elementor_container('dignitaries-visit.html')
inspect_elementor_container('govardhana-puja-2026.html')
inspect_elementor_container('pure-for-cure.html')
