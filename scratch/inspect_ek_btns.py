import re

for sp in ['ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html']:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    # Find all elementskit-btn
    matches = re.findall(r'(<div[^>]*class="[^"]*elementskit-[^"]*"[^>]*>[\s\S]*?elementskit-btn[\s\S]*?</div>)', c)
    print(f"=== {sp} ===")
    btn_matches = re.findall(r'(<a[^>]*class="[^"]*elementskit-btn[^"]*"[^>]*>[\s\S]*?</a>)', c)
    for b in btn_matches:
        print("BTN:", b.strip()[:200])
