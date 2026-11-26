import os, re

files = [f for f in os.listdir('.') if f.endswith('.html')]
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    # search for elementskit-btn
    ek_btns = re.findall(r'<a[^>]*class="[^"]*elementskit-btn[^"]*"[^>]*>[\s\S]*?</a>', c)
    # search for any button or link that says "Donate Now" or "Donate"
    all_donate_btns = re.findall(r'<a[^>]*href="[^"]*"[^>]*>[\s\S]*?Donate Now[\s\S]*?</a>', c, re.I)
    if ek_btns:
        print(f"{f}: has {len(ek_btns)} elementskit-btn, {len(all_donate_btns)} Donate Now links")
