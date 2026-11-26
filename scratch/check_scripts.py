import re

with open('support-education.html', 'r', encoding='utf-8') as f:
    c = f.read()

print('custom.js in support-education.html:', 'custom.js' in c)
for m in re.finditer(r'<script[^>]*src=["\']([^"\']*)["\']', c):
    print('  Script:', m.group(1))
