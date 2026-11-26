with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '<header' in l:
        print(f"Header start at line {i+1}: {l.strip()[:80]}")
    if '</header>' in l:
        print(f"Header end at line {i+1}: {l.strip()[:80]}")
