import os
import re

files = [f for f in os.listdir('.') if f.endswith('.html')]
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'Only one donation form per page allowed' in c or 'webxdp-error-message' in c:
        matches = re.findall(r'<div class="elementor-shortcode">.*?</div>', c, re.DOTALL)
        print(f"=== {f} ({len(matches)} matches) ===")
        for m in matches:
            print(" ", m[:150])
