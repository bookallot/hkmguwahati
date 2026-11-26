import urllib.request
import re

req = urllib.request.Request(
    'https://hkmguwahati.org/',
    headers={'User-Agent': 'Mozilla/5.0'}
)
with urllib.request.urlopen(req, timeout=10) as response:
    html = response.read().decode('utf-8', errors='ignore')

pos = html.find('7b14df7')
if pos != -1:
    # find enclosing section
    sec_start = html.rfind('<section', 0, pos)
    sec_end = html.find('</section>', pos) + 10
    print("=== Section enclosing 7b14df7 ===")
    print(html[sec_start:sec_end])
