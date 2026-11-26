import re

with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

cards = re.findall(r'<div class="col-lg-3 col-md-6 mb-4">.*?</div>\s*</div>\s*</div>\s*</div>', text, re.DOTALL)
print(f"Total cards found in donate.html: {len(cards)}")
for i, c in enumerate(cards):
    title_m = re.search(r'<h4[^>]*>(.*?)</h4>', c)
    title = title_m.group(1).strip() if title_m else 'No title'
    rate_m = re.search(r'class="badge[^"]*"[^>]*>(.*?)</span>', c)
    rate = rate_m.group(1).strip() if rate_m else 'No rate'
    img_m = re.search(r'src="([^"]+)"', c)
    img = img_m.group(1) if img_m else 'No img'
    btn_m = re.search(r'<a[^>]+class="[^"]*(?:btn|donate)[^"]*"[^>]*>(.*?)</a>', c)
    btn = btn_m.group(0) if btn_m else 'No btn'
    print(f"[{i+1}] {title} | Rate: {rate} | Img: {img}")
    print(f"     Btn: {btn}")
