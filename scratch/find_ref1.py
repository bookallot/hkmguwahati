import os
import re

files = [f for f in os.listdir('.') if f.endswith('.html')]
results = {}

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    has_ref1 = 'webxdp' in content or 'Only One Donation Form' in content or '80G Of IT Act' in content
    if has_ref1:
        # find snippets
        snippets = []
        if 'webxdp' in content:
            snippets.append('has webxdp')
        if 'Only One Donation Form' in content:
            snippets.append('has Only One Donation Form')
        if '80G Of IT Act' in content:
            snippets.append('has 80G Of IT Act')
        results[f] = snippets

print("Files matching Reference 1 text/classes:")
for k, v in results.items():
    print(f"  {k}: {v}")
