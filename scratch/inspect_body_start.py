with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[450:525]):
    print(f"{451+i}: {l}", end='')
