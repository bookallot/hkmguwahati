import http.server
import socketserver
import threading
import urllib.request
import time

PORT = 8099

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass # silent

httpd = socketserver.TCPServer(("", PORT), Handler)
t = threading.Thread(target=httpd.serve_forever)
t.daemon = True
t.start()
print(f"Server started on port {PORT}")

test_pages = [
    "index.html",
    "about-us.html",
    "srila-prabhupada.html",
    "krishna.html",
    "yugadharma.html",
    "bhagavad-gita.html",
    "chaitanya-mahaprabhu.html",
    "krishna-consciousness.html"
]

all_ok = True
for p in test_pages:
    url = f"http://127.0.0.1:{PORT}/{p}"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            print(f"{p}: HTTP {resp.status}, length: {len(resp.read())}")
    except Exception as e:
        print(f"{p}: FAILED ({e})")
        all_ok = False

httpd.shutdown()
if all_ok:
    print("All tested pages returned HTTP 200 OK!")
else:
    print("Some tests failed.")
