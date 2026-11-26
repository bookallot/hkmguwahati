import re

with open('about-us.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('liveDonationModal')
sub = text[idx:idx+3000]

m = [m.start() for m in re.finditer('100%', sub)]
for pos in m:
    print("  100% at:", sub[pos-30:pos+30])
