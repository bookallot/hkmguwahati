from bs4 import BeautifulSoup

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

for h in soup.find_all(['h1', 'h2', 'h3', 'h4']):
    if 'Sneak Peeks' in h.text:
        print("Heading:", h.text)
        parent = h.parent
        for _ in range(3):
            if parent:
                print("Parent:", parent.name, parent.get('class'))
                parent = parent.parent
        
        # Look for gallery container after heading
        container = h.find_next(class_=lambda c: c and ('gallery' in str(c) or 'elementor-image-gallery' in str(c) or 'unite' in str(c)))
        if container:
            print("Gallery container found:", container.name, container.get('class'))
            print("Number of imgs in gallery container:", len(container.find_all('img')))
            for img in container.find_all('img')[:5]:
                print("  img src:", img.get('src') or img.get('data-image'))
        else:
            print("No gallery container found directly, checking siblings")
            next_div = h.find_next('div')
            if next_div:
                print("Next div:", next_div.get('class'), "imgs:", len(next_div.find_all('img')))
