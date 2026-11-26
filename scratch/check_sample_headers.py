for page in ['support-education.html', 'annadanam-seva.html', 'index.html', 'donate.html']:
    with open(page, 'r', encoding='utf-8') as f:
        c = f.read()
    import re
    tb = re.search(r'<div class="top__bar-left">[\s\S]*?</div>', c)
    hb = re.search(r'<a[^>]*class="[^"]*hkm-donate-orange-btn[^"]*"[^>]*>[\s\S]*?</a>', c)
    print(f"=== {page} ===")
    print("  Topbar:", tb.group(0).strip() if tb else None)
    print("  Header btn:", hb.group(0).strip() if hb else None)
