with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'breadcrumb' in line.lower() or 'footer' in line.lower() or 'subscribe' in line.lower():
        print(f"Line {i+1}: {line.strip()[:100]}")
