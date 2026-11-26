import re

for page in ['nitya-sevas.html', 'ekadashi-seva.html', 'support-education.html', 'annadanam-seva.html']:
    with open(page, 'r', encoding='utf-8') as f:
        c = f.read()
    imgs = re.findall(r'<img[^>]*src=[\'"]([^\'"]+)[\'"]', c)
    print(f"=== {page} ===")
    for img in imgs:
        if not any(x in img.lower() for x in ['logo', 'footer', 'topbar', 'prabhupada', 'icon']):
            print(" ", img)
