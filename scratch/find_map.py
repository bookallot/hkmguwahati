import re

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos = idx.find('visit-us-section')
if pos != -1:
    print("Found visit-us-section at pos:", pos)
    print(idx[pos-200:pos+1500])
else:
    # search for iframe google map
    m = re.search(r'<iframe[^>]*google\.com/maps.*?></iframe>', idx)
    if m:
        p = m.start()
        print("Found map at:", p)
        print(idx[p-300:p+1200])
