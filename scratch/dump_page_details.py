import re, json

pages = ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]
details = {}

for p in pages:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    # Extract breadcrumbs
    bc = re.findall(r'<div class="breadcrumb.*?>(.*?)</div>', html, re.DOTALL | re.IGNORECASE)
    
    # Extract article title and subtitle
    # In conbix theme: entry-title or page-title or section-title
    titles = re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', html, re.DOTALL | re.IGNORECASE)
    
    # Split at initiatives
    parts = html.split('Our Popular Initiatives')
    main_section = parts[0] if len(parts) > 1 else html
    
    # Extract all text blocks/paragraphs from main_section
    # Look for elementor-widget-container or entry-content
    paragraphs = []
    # match <p>...</p>
    for m in re.finditer(r'<p[^>]*>(.*?)</p>', main_section, re.DOTALL | re.IGNORECASE):
        txt = re.sub(r'<[^>]+>', '', m.group(1)).strip()
        if len(txt) > 20 and not 'cookie' in txt.lower() and not 'copyright' in txt.lower():
            # preserve bold/italic/quotes if any
            clean_html = m.group(1).strip()
            paragraphs.append(clean_html)
            
    details[p] = {
        "title": titles[0] if titles else "",
        "paragraphs": paragraphs
    }

with open("scratch/page_details.json", "w", encoding="utf-8") as out:
    json.dump(details, out, indent=2)

for p, d in details.items():
    print(f"=== {p} ===")
    print("Main title:", re.sub(r'<[^>]+>', '', d["title"]).strip())
    print(f"Paragraphs count: {len(d['paragraphs'])}")
    for i, para in enumerate(d["paragraphs"]):
        print(f"[{i+1}] {re.sub(r'<[^>]+>', '', para)[:140]}...")
