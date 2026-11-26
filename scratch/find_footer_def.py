with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'FOOTER' in l:
        print(f"Line {i}: {l[:80]}")
