import re

files_with_section_paras = [
    'index.html', 'about-us.html', 'about.html', 'books.html',
    'contact-us.html', 'darshan.html', 'deepotsava.html', 'gita-daan.html',
    'services.html'
]

for f in files_with_section_paras:
    c = open(f, encoding='utf-8').read()
    print(f"=== {f} ===")
    for m in re.finditer(r'(<h2 class="section-title[^"]*"[^>]*>.*?</h2>\s*<p[^>]*>.*?</p>)', c, re.DOTALL):
        print("  ", m.group(0).replace('\n', ' '))
