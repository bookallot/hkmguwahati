import re

pages = ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]

for p in pages:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    parts = html.split('Our Popular Initiatives')
    content_area = parts[0] if len(parts) > 1 else html
    
    # Find all text widget containers or p elements
    # Let's extract the clean HTML of the text
    matches = re.findall(r'<div class="elementor-widget-container">(.*?)</div>\s*</div>', content_area, re.DOTALL)
    print(f"=== {p} text widgets ({len(matches)}) ===")
    widget_texts = []
    for m in matches:
        # clean out images or headings if separate
        clean_txt = re.sub(r'<img[^>]+>', '', m).strip()
        if len(re.sub(r'<[^>]+>', '', clean_txt).strip()) > 30:
            widget_texts.append(clean_txt)
            
    print(f"Found {len(widget_texts)} substantial widgets")
    with open(f"scratch/{p}_extracted.txt", "w", encoding="utf-8") as out_f:
        out_f.write("\n\n---\n\n".join(widget_texts))

print("Extraction completed!")
