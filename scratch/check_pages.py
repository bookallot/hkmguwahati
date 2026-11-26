import glob
import re

print("Searching for pages with donate buttons...")
for fname in sorted(glob.glob('*.html')):
    with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    btns = re.findall(r'<[a-z]+[^>]+(?:Donate Now|btn-seva|hkm-donate-card-btn|liveDonationModal)[^>]*>', content, re.IGNORECASE)
    if btns:
        print(f"{fname}: {len(btns)} buttons")
        for b in btns[:2]:
            print("  ", b.strip()[:100])
