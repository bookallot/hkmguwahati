import os
import re

for root, dirs, files in os.walk('css'):
    for f in files:
        if f.endswith('.css'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as cfile:
                c = cfile.read()
                if 'hk-init' in c:
                    print(f"Found hk-init in {p}!")
