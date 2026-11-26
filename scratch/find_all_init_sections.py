import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

matching_files = []
for f in html_files:
    with open(f, 'r', encoding='utf-8') as fl:
        c = fl.read()
    if 'Explore Our Social & Spiritual Initiatives' in c or 'hk-init-card' in c or 'hk-initiative-grid' in c:
        matching_files.append(f)

print(f"Total files with Initiatives section: {len(matching_files)}")
for f in matching_files:
    print(" ", f)
