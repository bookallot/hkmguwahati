import urllib.request
import os

missing = ['post-6527.css', 'post-11905.css', 'post-13340.css', 'post-12243.css']
headers = {'User-Agent': 'Mozilla/5.0'}

for f in missing:
    url = f"https://hkmguwahati.org/wp-content/uploads/elementor/css/{f}"
    dest = os.path.join('elementor', 'css', f)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
            with open(dest, 'wb') as out:
                out.write(data)
            print(f"Downloaded {f} ({len(data)} bytes)")
    except Exception as e:
        print(f"Failed {f}: {e}")
