import re

sample_files = ['donate.html', 'index.html', 'support-education.html', 'about-us.html']
for sf in sample_files:
    with open(sf, 'r', encoding='utf-8') as f:
        text = f.read()
    m = re.search(r'(<!--\s*Live Donation Modal.*?</div>\s*</div>\s*</div>\s*</div>)', text, re.DOTALL)
    if m:
        print(f"=== {sf} ===")
        print("Start:", m.group(1)[:120])
        print("End:", m.group(1)[-80:])
        print("Length:", len(m.group(1)))
    else:
        print(f"Pattern not found in {sf}")
