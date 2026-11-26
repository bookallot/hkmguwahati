import urllib.request
import re

try:
    req = urllib.request.Request(
        'https://hkmguwahati.org/contact-us/',
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    with urllib.request.urlopen(req, timeout=5) as response:
        html = response.read().decode('utf-8', errors='ignore')
    print("Fetched hkmguwahati.org/contact-us/ successfully. Length:", len(html))
    # search for map or directions
    for line in html.splitlines():
        if 'directions' in line.lower() or 'maps.google' in line.lower() or 'visiting enquiries' in line.lower():
            print("Found line:", line[:150])
except Exception as e:
    print("Could not fetch remote:", e)
