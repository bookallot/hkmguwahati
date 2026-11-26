import glob
import re

print("=== Checking all Donate buttons and their target Sevas ===")
card_button_count = 0
for fname in sorted(glob.glob("*.html")):
    with open(fname, "r", encoding="utf-8") as f:
        c = f.read()
    
    # find all card buttons
    btns = re.findall(r'<[a-z]+[^>]+(?:hkm-donate-card-btn|btn-seva|liveDonationModal)[^>]*>', c, re.I)
    btns = [b for b in btns if not b.startswith('<div') and not b.startswith('<h5') and 'btn-close' not in b]
    if btns:
        card_button_count += len(btns)
        print(f"\n{fname} ({len(btns)} buttons):")
        for b in btns:
            seva = re.search(r'data-seva="([^"]*)"', b)
            amt = re.search(r'data-amt="([^"]*)"', b)
            cat = re.search(r'data-category="([^"]*)"', b)
            onclick = re.search(r'onclick="([^"]*)"', b)
            
            s_val = seva.group(1) if seva else "NONE"
            a_val = amt.group(1) if amt else "NONE"
            c_val = cat.group(1) if cat else "NONE"
            print(f"  - seva='{s_val}', amt='{a_val}', cat='{c_val}'")

print(f"\nTotal card buttons checked: {card_button_count}")
