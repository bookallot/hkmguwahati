import urllib.request
import re

req = urllib.request.Request(
    'https://hkmguwahati.org/contact-us/',
    headers={'User-Agent': 'Mozilla/5.0'}
)
with urllib.request.urlopen(req, timeout=10) as response:
    html = response.read().decode('utf-8', errors='ignore')

pos = html.find('maps.google.com')
if pos != -1:
    print("=== contact-us map snippet ===")
    print(html[pos-300:pos+1500])

# Also check home page https://hkmguwahati.org/
req2 = urllib.request.Request(
    'https://hkmguwahati.org/',
    headers={'User-Agent': 'Mozilla/5.0'}
)
with urllib.request.urlopen(req2, timeout=10) as response:
    html2 = response.read().decode('utf-8', errors='ignore')

pos2 = html2.find('maps.google.com')
if pos2 != -1:
    print("=== home page map snippet ===")
    print(html2[pos2-300:pos2+1500])
