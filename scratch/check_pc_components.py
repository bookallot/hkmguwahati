with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
print("Length:", len(text))
print("Header has donate.html:", 'href="donate.html"' in text)
print("Footer has liveDonationModal:", 'liveDonationModal' in text)
