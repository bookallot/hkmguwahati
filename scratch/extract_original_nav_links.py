import re

with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    html = f.read()

# find header menubar
menu_start = html.find('header__area-menubar')
if menu_start == -1:
    menu_start = html.find('nav class')

menu_snippet = html[menu_start:menu_start+15000]

# extract all links
links = re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', menu_snippet, re.DOTALL)
print(f"Total links found in header: {len(links)}")
for h, t in links:
    clean = re.sub(r'<[^>]+>', '', t).strip()
    if clean:
        print(f"{clean:40} -> {h}")
