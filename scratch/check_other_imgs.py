import re

for p in ["yugadharma", "krishna-consciousness"]:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    print("="*40, p)
    # Search for all image tags in entry content
    imgs = re.findall(r'<img[^>]+>', html, flags=re.IGNORECASE)
    for img in imgs:
        if not any(x in img.lower() for x in ['logo', 'colored_logo', 'white-blank', 'mandir_colored', 'prabhupada-rund', 'footer']):
            print("  IMG:", img)
