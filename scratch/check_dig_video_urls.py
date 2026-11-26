import re

with open('scratch/krishna.html', 'r', encoding='utf-8') as f:
    html = f.read()

# search for DIGNITARIES VISIT
match = re.search(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>.*?DIGNITARIES.*?</a>', html, re.IGNORECASE)
if match:
    print("Dignitaries link:", match.group(0))

match2 = re.search(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>.*?VIDEO.*?</a>', html, re.IGNORECASE)
if match2:
    print("Video link:", match2.group(0))
