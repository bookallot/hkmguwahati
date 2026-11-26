import glob, re

html_files = glob.glob('*.html')
issues = []
for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    # find links with donate.html that have onclick or modal triggers
    matches = re.findall(r'<a[^>]+href=[\'"][^\'"]*donate\.html[^\'"]*[\'"][^>]*>', content)
    for m in matches:
        if 'onclick' in m or 'data-bs-toggle' in m or 'modal' in m:
            issues.append((hf, m))

print("Total issues found:", len(issues))
for hf, m in issues[:10]:
    print(f"{hf}: {m}")
