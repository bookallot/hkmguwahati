import http.server
import socketserver
import threading
import urllib.request
import time
import os

PORT = 8089

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
        httpd.serve_forever()

t = threading.Thread(target=start_server, daemon=True)
t.start()
time.sleep(1)

pages_to_test = [
    # Core pages
    'index.html',
    'about-us.html',
    'srila-prabhupada.html',
    'krishna.html',
    'yugadharma.html',
    'bhagavad-gita.html',
    'chaitanya-mahaprabhu.html',
    'krishna-consciousness.html',
    # Gallery
    'culture-camp-2026.html',
    'pfc-kiosk-inauguration.html',
    'new-classroom-block-inauguration-at-great-india-talent-school.html',
    'varshikotsav-2026.html',
    'spiritual-retreat.html',
    'sbi-guwahati-donates-school-bus.html',
    'inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html',
    'govardhana-puja-2026.html',
    'vijaya-dashami-2026.html',
    'sri-radhashtami-2026.html',
    'sri-krishna-janmashtami-2026.html',
    'srila-prabhupada-appearance-day-2026.html',
    'sri-balram-purnima-2026.html',
    'sri-jagannath-rath-yatra-2026.html',
    'narasimha-chaturdashi-2026.html',
    'sri-ram-navami-2026.html',
    'gaura-purnima-2026.html',
    'dignitaries-visit.html',
    # Initiatives
    'icvk.html',
    'pure-for-cure.html',
    'spiritual-tours.html',
    'krishna-aashraya.html',
    'gokul-school.html',
    'youth-empowerment-club.html',
    # Sevas
    'support-education.html',
    'annadanam-seva.html',
    'support-construction.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'brick-seva.html'
]

passed = 0
failed = []

for page in pages_to_test:
    url = f"http://localhost:{PORT}/{page}"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=3) as resp:
            if resp.status == 200:
                content = resp.read()
                passed += 1
                print(f"[OK 200] {page} ({len(content)} bytes)")
            else:
                failed.append((page, resp.status))
                print(f"[FAIL {resp.status}] {page}")
    except Exception as e:
        failed.append((page, str(e)))
        print(f"[ERR] {page}: {e}")

print(f"\n==========================================")
print(f"Results: {passed}/{len(pages_to_test)} PASSED")
if failed:
    print(f"Failed pages: {failed}")
else:
    print("ALL 40 PAGES RETURN HTTP 200 OK!")
