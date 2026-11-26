import re

pages = ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]

for p in pages:
    with open(f"scratch/{p}.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    print("=" * 60)
    print("PAGE:", p)
    # Find entry content or elementor section
    # Let's search for the main heading and paragraphs
    # Remove script and style tags
    clean = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', html, flags=re.DOTALL | re.IGNORECASE)
    
    # Find breadcrumbs or header title
    titles = re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', clean, flags=re.IGNORECASE | re.DOTALL)
    for t in titles[:3]:
        print("Heading:", re.sub(r'<[^>]+>', '', t).strip())
    
    # Find all paragraphs before "Our Popular Initiatives"
    parts = clean.split('Our Popular Initiatives')
    main_body = parts[0] if len(parts) > 1 else clean
    
    paras = re.findall(r'<p[^>]*>(.*?)</p>', main_body, flags=re.IGNORECASE | re.DOTALL)
    clean_paras = [re.sub(r'<[^>]+>', '', p).strip() for p in paras if len(re.sub(r'<[^>]+>', '', p).strip()) > 30]
    
    print(f"Total main paragraphs: {len(clean_paras)}")
    for i, cp in enumerate(clean_paras[:5]):
        print(f" P{i+1}:", cp[:120], "...")
    
    # Find images in main body
    imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', main_body, flags=re.IGNORECASE)
    key_imgs = [img for img in imgs if not any(x in img.lower() for x in ['logo', 'icon', 'loader'])]
    print("Key Images:", key_imgs)
