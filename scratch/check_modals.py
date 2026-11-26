import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

for m in re.finditer(r'<div[^>]*modal[^>]*>.*?</div>\s*</div>\s*</div>', c, re.DOTALL):
    print('Modal:', m.group(0)[:300])

for m in re.finditer(r'class="[^"]*video-play[^"]*"[^>]*href="([^"]+)"', c):
    print('Video link:', m.group(0))

for m in re.finditer(r'<a[^>]*video[^>]*href="([^"]+)"', c):
    print('A tag video link:', m.group(0))
