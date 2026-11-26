import re

def get_full_clean_paras(page_name):
    with open(f"scratch/{page_name}.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    parts = html.split('Our Popular Initiatives')
    content = parts[0] if len(parts) > 1 else html
    
    # find all p tags
    paras = re.findall(r'<p[^>]*>(.*?)</p>', content, re.DOTALL | re.IGNORECASE)
    cleaned = []
    for p in paras:
        clean_text = re.sub(r'<[^>]+>', '', p).strip()
        if len(clean_text) > 25 and not any(w in clean_text.lower() for w in ['cookie', 'copyright', 'rights reserved', 'browser']):
            cleaned.append(p.strip())
    return cleaned

for p in ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]:
    res = get_full_clean_paras(p)
    print(f"=== {p} ({len(res)} paragraphs) ===")
    for i, para in enumerate(res):
        print(f"[{i+1}] {para[:100]}...")
