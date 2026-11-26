import re

with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

cards = re.findall(r'<div class="elementskit-info-image-box.*?</div>\s*</div>\s*</div>', text, re.DOTALL)
for i, c in enumerate(cards):
    title_m = re.search(r'<h3[^>]*>(.*?)</h3>', c, re.DOTALL)
    title = title_m.group(1).strip() if title_m else 'Unknown'
    btn_m = re.search(r'<a[^>]*>(.*?)</a>', c, re.DOTALL)
    btn = btn_m.group(0) if btn_m else 'No btn'
    print(f"Card {i+1}: Title='{title}'")
    print(f"  Btn: {btn}")
