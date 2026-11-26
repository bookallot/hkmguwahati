import glob, re

files = glob.glob('*.html')
issues = []
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    # Check topbar donate link
    m = re.search(r'<div class="top__bar-left">\s*(<a[^>]+>.*?</a>)', content, re.DOTALL)
    if m:
        link = m.group(1)
        if 'donate.html' not in link or 'onclick' in link or 'modal' in link:
            issues.append((f, link.strip()))
    else:
        issues.append((f, "No top__bar-left found"))

print(f"Topbar issues found: {len(issues)}")
for f, issue in issues[:10]:
    print(f"{f}: {issue}")
