with open('scratch/generate_philosophy_pages.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for l in lines[40:120]:
    print(l, end='')
