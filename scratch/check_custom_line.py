with open('js/custom.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[120:150], start=121):
    print(f"{i}: {l.rstrip()}")
