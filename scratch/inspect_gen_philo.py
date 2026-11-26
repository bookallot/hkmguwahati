with open('scratch/generate_philosophy_pages.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Total lines in generate_philosophy_pages.py:", len(lines))
for l in lines[:40]:
    print(l, end='')
