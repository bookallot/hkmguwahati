with open('js/custom.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[134:173], start=135):
    print(f"{i}: {l.rstrip()}")
