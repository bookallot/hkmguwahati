import os
import re
from bs4 import BeautifulSoup

def build_single_page(filename, category_name, category_subtitle):
    raw_path = os.path.join('scratch', 'raw_pages', filename)
    with open(raw_path, 'r', encoding='utf-8') as f:
        raw_soup = BeautifulSoup(f.read(), 'html.parser')

    # Get page title
    title_tag = raw_soup.find('title')
    raw_title = title_tag.text.strip() if title_tag else filename[:-5]
    clean_title = re.sub(r'\s*-\s*HARE KRISHNA MANDIR.*', '', raw_title, flags=re.IGNORECASE).strip()

    # Find elementor root
    elem = raw_soup.find('div', class_=lambda c: c and 'elementor' in c and ('elementor-type-wp-page' in c or 'elementor-type-page' in c or 'elementor-page' in c) if isinstance(c, str) else False)
    if not elem:
        elem = raw_soup.find('div', class_='elementor')
    
    post_id = None
    if elem:
        post_id = elem.get('data-elementor-id')
        if not post_id:
            for cls in elem.get('class', []):
                if cls.startswith('elementor-') and cls[10:].isdigit():
                    post_id = cls[10:]
                    break

    # Extract any in-page styles or elementor inline styles
    inline_styles = []
    for s in raw_soup.find_all('style'):
        txt = s.text.strip()
        if 'elementor' in txt or 'sp-e' in txt or 'wp-' in txt:
            inline_styles.append(txt)

    # Clean elementor html: replace internal hkmguwahati.org links with .html
    elem_html = str(elem) if elem else '<div class="container py-5"><p>Content coming soon.</p></div>'
    
    # URL replacements
    elem_html = re.sub(r'https?://hkmguwahati\.org/([a-zA-Z0-9\-_]+)/', r'\1.html', elem_html)

    print(f"Page: {clean_title} | Post ID: {post_id} | Elementor HTML len: {len(elem_html)}")

build_single_page('culture-camp-2026.html', 'EVENT GALLERY', 'HARE KRISHNA MANDIR')
build_single_page('annadanam-seva.html', 'SEVAS', 'DEVOTIONAL SERVICE')
build_single_page('pure-for-cure.html', 'INITIATIVE', 'OUR INITIATIVES')
