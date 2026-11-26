import os, re

with open('about-us.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("File size:", len(html))

# Check CSS
css_files = re.findall(r'<link[^>]*href=[\'"]([^\'"]+\.css)[\'"]', html)
for c in css_files:
    if not c.startswith('http'):
        print(f"CSS: {c} -> {os.path.exists(c)}")

# Check JS
js_files = re.findall(r'<script[^>]*src=[\'"]([^\'"]+\.js)[\'"]', html)
for j in js_files:
    if not j.startswith('http'):
        print(f"JS: {j} -> {os.path.exists(j)}")

# Check Images
imgs = re.findall(r'<img[^>]*src=[\'"]([^\'"]+)[\'"]', html)
print(f"\nTotal images: {len(imgs)}")
for img in imgs:
    clean_img = img.split('?')[0]
    if not clean_img.startswith('http') and not clean_img.startswith('data:'):
        print(f"Image: {clean_img} -> {os.path.exists(clean_img)}")

# Check internal links
links = re.findall(r'href=[\'"]([^\'"]+\.html[^\'"]*)[\'"]', html)
print(f"\nTotal HTML links: {len(links)}")
for l in set(links):
    base = l.split('#')[0]
    print(f"Link: {l} -> {os.path.exists(base)}")

# Check anchor targets
anchors = ['krishna', 'gita', 'about-overview', 'about-deities', 'about-initiatives', 'about-philosophy']
for a in anchors:
    print(f"Anchor #{a} present:", f'id="{a}"' in html)
