import re

for p in ["yugadharma"]:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    parts = html.split('Our Popular Initiatives')
    content = parts[0]
    
    # get text between team__area-title and Our Popular Initiatives
    idx = content.find('team__area-title')
    article_html = content[idx:]
    
    # print clean text pieces
    pieces = re.findall(r'<(?:p|h[1-4]|div class="elementor-widget-container")[^>]*>(.*?)</(?:p|h[1-4]|div)>', article_html, re.DOTALL | re.IGNORECASE)
    print("=== PIECES FOR YUGADHARMA ===")
    for piece in pieces:
        clean = re.sub(r'<[^>]+>', ' ', piece).strip()
        if len(clean) > 15:
            print("---", clean[:120])
