import os, re

seva_pages = [
    'annadanam-seva.html',
    'brick-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'support-construction.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'support-education.html'
]

for sp in seva_pages:
    if not os.path.exists(sp):
        continue
    with open(sp, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all <a> or <button> with "Donate Now" (case insensitive)
    matches = re.findall(r'(<(?:a|button)[^>]*>[\s\S]*?Donate Now[\s\S]*?</(?:a|button)>)', content, re.I)
    print(f"=== {sp} (Found {len(matches)} Donate Now buttons) ===")
    for m in matches:
        # print first 150 chars of button
        print("  ", m.strip()[:180].replace('\n', ' '))
