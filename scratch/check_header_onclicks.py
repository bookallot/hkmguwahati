import glob, re

files = glob.glob('*.html')
onclick_header_btns = []
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'hkm-donate-orange-btn' in c:
        m = re.findall(r'<a[^>]*class="[^"]*hkm-donate-orange-btn[^"]*"[^>]*>', c)
        for tag in m:
            if 'onclick' in tag or 'javascript:void' in tag:
                onclick_header_btns.append((f, tag))
    if 'top__bar-left' in c:
        m_top = re.findall(r'<div class="top__bar-left">[\s\S]*?</div>', c)
        for block in m_top:
            if 'onclick' in block or 'javascript:void' in block:
                onclick_header_btns.append((f, block))

print(f"Found {len(onclick_header_btns)} tags with onclick/javascript:void in header/topbar:")
for f, tag in onclick_header_btns[:10]:
    print(f"  {f}: {tag.strip()[:100]}")
