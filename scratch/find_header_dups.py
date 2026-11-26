import os
import re

for fname in os.listdir('.'):
    if fname.endswith('.html'):
        with open(fname, 'r', encoding='utf-8') as f:
            content = f.read()
        # Find if there are multiple occurrences of 'INITIATIVE' or 'SEVAS' in the nav/header area
        header_start = content.find('<header')
        header_end = content.find('</header>')
        if header_start != -1 and header_end != -1:
            header = content[header_start:header_end]
            # count occurrences of 'INITIATIVE'
            init_count = len(re.findall(r'INITIATIVE\s*\+', header))
            if init_count > 1:
                print(f"[DUPLICATE IN HEADER] {fname}: INITIATIVE + appears {init_count} times!")
