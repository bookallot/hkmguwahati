with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'EKADASHI SEVA' in line or 'HOME' in line or 'sevas-breadcrumb' in line:
        print(f"Line {i+1}: {line.strip()[:100]}")
