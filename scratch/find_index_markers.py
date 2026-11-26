with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if any(k in line.lower() for k in ['topbar', 'hkm-main-header', 'subscribe', 'footer__two']):
        print(f"{idx+1}: {line.strip()[:80]}")
