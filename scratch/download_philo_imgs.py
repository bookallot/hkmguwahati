import re, urllib.request, ssl, os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
headers = {'User-Agent': 'Mozilla/5.0'}

# Download any missing images to images/
imgs_to_check = [
    ("images/g03-krishna-with-cow.jpg", "https://hkmguwahati.org/wp-content/uploads/2025/01/g03-krishna-with-cow-1200x800-1.jpg"),
    ("images/bhagavad-gita-jayanti.jpg", "https://hkmguwahati.org/wp-content/uploads/2022/12/bhagavad-gita-jayanti-1200x800-1-1024x683.jpg"),
    ("images/lord-chaitanya.jpg", "https://hkmguwahati.org/wp-content/uploads/2025/01/lord-chaitanya.jpg"),
]

for local_path, url in imgs_to_check:
    if not os.path.exists(local_path):
        print(f"Downloading {url} -> {local_path}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, context=ctx, timeout=15) as r, open(local_path, 'wb') as out_f:
                out_f.write(r.read())
            print(f"  -> Saved {local_path} ({os.path.getsize(local_path)} bytes)")
        except Exception as e:
            print(f"  -> Error: {e}")
    else:
        print(f"Already exists: {local_path}")
