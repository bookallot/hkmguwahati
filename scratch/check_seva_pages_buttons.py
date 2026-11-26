with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[400:500], start=401):
    print(f"{i}: {l.rstrip()[:120]}")
