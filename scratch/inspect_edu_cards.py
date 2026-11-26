with open('support-education.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
cards = re.findall(r'<div class="elementskit-info-image-box[\s\S]*?</div>\s*</div>\s*</div>\s*</div>\s*</div>', c)
print(f"Found {len(cards)} cards in support-education.html:")
for card in cards:
    title = re.search(r'<h[1-6][^>]*>([\s\S]*?)</h[1-6]>', card)
    btn = re.search(r'<a[^>]*elementskit-btn[^>]*>[\s\S]*?</a>', card)
    print("  Card title:", title.group(1).strip() if title else None)
    print("  Card btn:", btn.group(0).strip()[:100] if btn else None)
