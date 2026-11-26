import urllib.request
import re
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = {
    "krishna": "https://hkmguwahati.org/krishna/",
    "yugadharma": "https://hkmguwahati.org/yugadharma/",
    "bhagavad-gita": "https://hkmguwahati.org/bhagavad-gita/",
    "chaitanya-mahaprabhu": "https://hkmguwahati.org/chaitanya-mahaprabhu-2/",
    "krishna-consciousness": "https://hkmguwahati.org/krishna-consciousness/"
}

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

results = {}

for name, url in urls.items():
    print(f"Fetching {name} from {url}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=20) as res:
            html = res.read().decode('utf-8', errors='ignore')
            
            # Find title
            title_m = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE | re.DOTALL)
            title = title_m.group(1).strip() if title_m else ""
            
            # Save raw html
            with open(f"scratch/{name}.html", "w", encoding="utf-8") as raw_f:
                raw_f.write(html)
            
            # Extract headings
            headings = [h.strip() for h in re.findall(r'<h[1-4][^>]*>(.*?)</h[1-4]>', html, re.IGNORECASE | re.DOTALL)]
            clean_headings = [re.sub(r'<[^>]+>', '', h).strip() for h in headings if len(h.strip()) > 2]
            
            # Extract images
            imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html, re.IGNORECASE)
            content_imgs = [img for img in imgs if not any(x in img.lower() for x in ['logo', 'icon', 'loader', 'avatar'])]
            
            results[name] = {
                "title": title,
                "headings": clean_headings[:8],
                "images": content_imgs[:8]
            }
            print(f"  -> Saved scratch/{name}.html (title: {title}, headings: {len(clean_headings)}, imgs: {len(content_imgs)})")
    except Exception as e:
        print(f"  -> Error fetching {url}: {e}")

with open("scratch/philosophy_summary.json", "w", encoding="utf-8") as sf:
    json.dump(results, sf, indent=2)
print("Done fetching!")
