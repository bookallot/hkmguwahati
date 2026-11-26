import glob, re

files = glob.glob('*.html')
issues = []
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    m = re.search(r'<div class="hkm-header-right">.*?</div>\s*</div>\s*</header>', content, re.DOTALL)
    if m:
        block = m.group(0)
        if 'donate.html' not in block or 'onclick' in block or 'modal' in block:
            issues.append((f, block.strip()))

print(f"Header donate button issues: {len(issues)}")
for f, issue in issues[:10]:
    print(f"{f}: {issue}")
