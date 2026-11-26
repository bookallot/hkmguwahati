import re

with open('video.html', 'r', encoding='utf-8') as f:
    c = f.read()

iframes = re.findall(r'<iframe[^>]*src=["\']([^"\']+)["\']', c)
print('Video.html iframes count:', len(iframes))
for src in iframes[:5]:
    print(' ', src)
