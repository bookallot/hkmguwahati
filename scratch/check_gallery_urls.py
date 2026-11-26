import re

with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    html = f.read()

# find all links inside the gallery navigation
nav_start = html.find('GALLERY')
if nav_start != -1:
    nav_snip = html[nav_start:nav_start+4000]
    links = re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', nav_snip, re.DOTALL)
    for href, text in links:
        clean = re.sub(r'<[^>]+>', '', text).strip()
        print(f"{clean} -> {href}")
