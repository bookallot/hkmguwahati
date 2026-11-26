with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('Length of donate.html:', len(text))
for sec in ['Nitya Seva', 'Special Seva', 'Charitable Seva', 'Direct Bank Transfer']:
    print(f"'{sec}' in donate.html?", sec in text)

import re
imgs = re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', text)
print("Images in donate.html:", imgs)
