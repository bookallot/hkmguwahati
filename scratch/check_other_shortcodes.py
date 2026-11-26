for sp in ['brick-seva.html', 'hospital-feeding-seva.html', 'narasimha-havan-seva.html', 'support-construction.html']:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    print(f"=== {sp} ===")
    import re
    m = re.findall(r'<div[^>]*elementor-widget-shortcode.*?>', c)
    print("Shortcode tags:", len(m))
    if m:
        p = c.find('elementor-widget-shortcode')
        print(c[p-100:p+400])
