import glob, re

files = glob.glob('*.html')
pattern = re.compile(r'<!-- Live Donation Modal.*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL)

matched = 0
not_matched = []
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    if pattern.search(content):
        matched += 1
    else:
        not_matched.append(f)

print(f"Matched: {matched}/{len(files)}")
if not_matched:
    print("Not matched:", not_matched)
