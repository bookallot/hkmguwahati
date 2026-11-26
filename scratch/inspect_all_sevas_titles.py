import re

sevas_files = [
    'annadanam-seva.html',
    'brick-seva.html',
    'ekadashi-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'nitya-sevas.html',
    'support-construction.html',
    'support-education.html'
]

for f in sevas_files:
    c = open(f, encoding='utf-8').read()
    print(f"=== {f} ===")
    # Look for Page Header Title Section
    m_top = re.search(r'<!-- Page Header Title Section.*?-->([\s\S]*?)<!-- Main Content', c)
    if m_top:
        print("  TOP HEADER:\n", m_top.group(1).strip().replace('\n', ' '))
    
    # Look for team__area-title or section-title inside main
    m_inner = re.findall(r'<div class="team__area-title[^"]*"[^>]*>([\s\S]*?)</div>', c)
    for inn in m_inner:
        print("  INNER TITLE:\n", inn.strip().replace('\n', ' '))
