import os, re

with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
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

# Check background images
bg_imgs = re.findall(r'url\([\'"]*([^\'")]+)[\'"]*\)', html)
print(f"\nTotal background images: {len(bg_imgs)}")
for bg in bg_imgs:
    if not bg.startswith('http') and not bg.startswith('data:'):
        print(f"BG Image: {bg} -> {os.path.exists(bg)}")

# Check internal links
links = re.findall(r'href=[\'"]([^\'"]+\.html[^\'"]*)[\'"]', html)
print(f"\nTotal HTML links: {len(links)}")
for l in set(links):
    base = l.split('#')[0]
    print(f"Link: {l} -> {os.path.exists(base)}")
