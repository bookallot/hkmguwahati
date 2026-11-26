import re

with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    html = f.read()

menu_start = html.find('header__area-menubar')
menu_snippet = html[menu_start:menu_start+35000]

links = re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', menu_snippet, re.DOTALL)
print(f"Total links found in header: {len(links)}")
for i, (h, t) in enumerate(links):
    clean = re.sub(r'<[^>]+>', '', t).strip()
    if clean:
        print(f"[{i+1:02d}] {clean:45} -> {h}")
