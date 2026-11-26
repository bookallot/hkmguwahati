import re

pages = ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]

for p in pages:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    body_idx = html.find("<body")
    body = html[body_idx:] if body_idx != -1 else html
    
    sub = re.findall(r'<span class="subtitle-two">(.*?)</span>', body, re.IGNORECASE | re.DOTALL)
    h2 = re.findall(r'<div class="team__area-title[^"]*".*?<h2[^>]*>(.*?)</h2>', body, re.IGNORECASE | re.DOTALL)
    if not h2:
        h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', body, re.IGNORECASE | re.DOTALL)
    
    print(f"=== {p} ===")
    print("Subtitle:", sub[0].strip() if sub else "None")
    print("Heading 2:", re.sub(r'<[^>]+>', '', h2[0]).strip() if h2 else "None")
