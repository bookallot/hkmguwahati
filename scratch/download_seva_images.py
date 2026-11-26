import urllib.request
import os

images_to_download = [
    ('https://hkmguwahati.org/wp-content/uploads/2025/02/WhatsApp-Image-2025-02-27-at-5.59.02-PM.jpeg', 'images/bhog-aarti.jpg'),
    ('https://hkmguwahati.org/wp-content/uploads/2025/05/Ekadashi-Bhog-seva_.png', 'images/ekadashi-bhog-seva.png'),
    ('https://hkmguwahati.org/wp-content/uploads/2025/04/WhatsApp-Image-2025-04-25-at-11.04.03-AM.jpeg', 'images/mangal-aarti.jpg')
]

for url, dest in images_to_download:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
        with open(dest, 'wb') as fp:
            fp.write(data)
        print(f"Downloaded {url} -> {dest} ({len(data)} bytes)")
    except Exception as e:
        print(f"Could not download {url}: {e}")
