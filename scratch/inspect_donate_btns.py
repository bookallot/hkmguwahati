import re

with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

btns = re.findall(r'<button[^>]+hkm-donate-card-btn[^>]*>.*?</button>', text, re.DOTALL)
print(f"Total card buttons in donate.html: {len(btns)}")
for i, b in enumerate(btns):
    print(f"[{i+1}] {b.strip().replace(chr(10), ' ')}")
