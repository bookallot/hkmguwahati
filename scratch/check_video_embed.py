import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

for m in re.finditer(r'(https?://(?:www\.)?youtube\.com/[^\s"\'<>]+|https?://youtu\.be/[^\s"\'<>]+)', c):
    print('Found YT URL:', m.group(0))

for m in re.finditer(r'<div[^>]*class="[^"]*video[^"]*"[^>]*>.*?(?=</div>)', c, re.DOTALL):
    print('Video div:', m.group(0)[:200])

for m in re.finditer(r'<iframe[^>]*>.*?</iframe>', c, re.DOTALL):
    print('Iframe:', m.group(0)[:200])
