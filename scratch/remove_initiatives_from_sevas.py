import re

sevas_files = [
    'annadanam-seva.html',
    'brick-seva.html',
    'ekadashi-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'nitya-sevas.html',
    'support-construction.html',
    'support-education.html'
]

pattern = re.compile(
    r'(?:<!-- Initiatives Section.*?-->\s*)?<section[^>]*class="[^"]*hkm-initiatives-section[^"]*"[^>]*>[\s\S]*?</section>\s*',
    re.DOTALL
)

for f in sevas_files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    if pattern.search(content):
        updated = pattern.sub('', content)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(updated)
        print(f"Removed initiatives section from {f}")
    else:
        # Check if old format exists
        old_pattern = re.compile(r'(?:<!-- Initiatives Section.*?-->\s*)?<section[^>]*>[\s\S]*?Explore Our Social & Spiritual Initiatives[\s\S]*?</section>\s*', re.DOTALL)
        if old_pattern.search(content):
            updated = old_pattern.sub('', content)
            with open(f, 'w', encoding='utf-8') as fp:
                fp.write(updated)
            print(f"Removed old initiatives section from {f}")
        else:
            print(f"No initiatives section found in {f}")

# Also update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as fp:
    pc = fp.read()

if pattern.search(pc):
    pc = pattern.sub('', pc)
    with open('scratch/page_components.py', 'w', encoding='utf-8') as fp:
        fp.write(pc)
    print("Removed initiatives section from scratch/page_components.py")
else:
    print("Initiatives section not found in page_components.py with exact regex")
