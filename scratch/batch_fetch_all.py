import urllib.request
import ssl
import json
import time
import os
import re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}

pages = {
    # Gallery - Events
    "culture-camp-2026": "https://hkmguwahati.org/culture-camp-2026/",
    "pfc-kiosk-inauguration": "https://hkmguwahati.org/pfc-kiosk-inauguration/",
    "new-classroom-block-inauguration-at-great-india-talent-school": "https://hkmguwahati.org/new-classroom-block-inauguration-at-great-india-talent-school/",
    "varshikotsav-2026": "https://hkmguwahati.org/varshikotsav-2026/",
    "spiritual-retreat": "https://hkmguwahati.org/spiritual-retreat/",
    "sbi-guwahati-donates-school-bus": "https://hkmguwahati.org/sbi-guwahati-donates-school-bus/",
    "inauguration-of-of-satvik-food-distribution-kiosk-at-aiims": "https://hkmguwahati.org/inauguration-of-of-satvik-food-distribution-kiosk-at-aiims/",
    
    # Gallery - Festivals
    "govardhana-puja-2026": "https://hkmguwahati.org/govardhana-puja-2026/",
    "vijaya-dashami-2026": "https://hkmguwahati.org/vijaya-dashami-2026/",
    "sri-radhashtami-2026": "https://hkmguwahati.org/sri-radhashtami-2026/",
    "sri-krishna-janmashtami-2026": "https://hkmguwahati.org/sri-krishna-janmashtami-2026/",
    "srila-prabhupada-appearance-day-2026": "https://hkmguwahati.org/srila-prabhupada-appearance-day-2026/",
    "sri-balram-purnima-2026": "https://hkmguwahati.org/sri-balram-purnima-2026/",
    "sri-jagannath-rath-yatra-2026": "https://hkmguwahati.org/sri-jagganath-rath-yatra-2026/",
    "narasimha-chaturdashi-2026": "https://hkmguwahati.org/narasimha-chaturdashi-2026/",
    "sri-ram-navami-2026": "https://hkmguwahati.org/sri-ram-navami-2026/",
    "gaura-purnima-2026": "https://hkmguwahati.org/gaura-purnima-2026/",
    
    # Gallery - Dignitaries
    "dignitaries-visit": "https://hkmguwahati.org/dignitaries-visit/",
    
    # Initiatives
    "icvk": "https://hkmguwahati.org/service/icvk/",
    "pure-for-cure": "https://hkmguwahati.org/service/pure-for-cure/",
    "spiritual-tours": "https://hkmguwahati.org/service/spiritual-tours/",
    "krishna-aashraya": "https://hkmguwahati.org/service/krishna-aashraya/",
    "gokul-school": "https://hkmguwahati.org/service/gokul-school/",
    "youth-empowerment-club": "https://hkmguwahati.org/service/folk-friends-of-lord-krishna/",
    
    # Sevas
    "support-education": "https://hkmguwahati.org/support-education/",
    "annadanam-seva": "https://hkmguwahati.org/annadanam-seva-2/",
    "support-construction": "https://hkmguwahati.org/support-construction/",
    "hospital-feeding-seva": "https://hkmguwahati.org/hospital-feeding-seva/",
    "narasimha-havan-seva": "https://hkmguwahati.org/narasimha-havan-seva/",
    "ekadashi-seva": "https://hkmguwahati.org/ekadashi-seva/",
    "nitya-sevas": "https://hkmguwahati.org/nitya-sevas/",
    "brick-seva": "https://hkmguwahati.org/brick-seva/"
}

os.makedirs("scratch/raw_pages", exist_ok=True)
results = {}

for name, url in pages.items():
    raw_path = f"scratch/raw_pages/{name}.html"
    if os.path.exists(raw_path) and os.path.getsize(raw_path) > 1000:
        print(f"Already cached: {name}")
        continue
    
    print(f"Fetching {name} from {url}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=15) as res:
            html = res.read().decode('utf-8', errors='ignore')
            with open(raw_path, "w", encoding="utf-8") as rf:
                rf.write(html)
            print(f"  -> Saved {name}.html ({len(html)} bytes)")
    except Exception as e:
        print(f"  -> Failed to fetch {url}: {e}")
    time.sleep(0.3)

print("Batch fetch completed!")
