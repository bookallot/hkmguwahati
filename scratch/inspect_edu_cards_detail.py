import re

with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

# find all links or buttons with 'Donate' or elementskit-btn
for m in re.finditer(r'<a[^>]+(?:donate|btn)[^>]*>.*?</a>', text, re.IGNORECASE):
    print("BUTTON:", m.group())

# find all images in cards
for m in re.finditer(r'<img[^>]+>', text):
    src = m.group()
    if 'GS-Education' in src or 'meals' in src.lower() or 'uniform' in src.lower() or 'study' in src.lower() or 'sponsor' in src.lower():
        print("IMG:", src)
