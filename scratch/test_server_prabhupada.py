import http.server
import socketserver
import threading
import urllib.request
import time

PORT = 8098

Handler = http.server.SimpleHTTPRequestHandler
httpd = socketserver.TCPServer(("", PORT), Handler)

thread = threading.Thread(target=httpd.serve_forever)
thread.daemon = True
thread.start()
print(f"Server started on port {PORT}")

time.sleep(1)

test_pages = ['index.html', 'about-us.html', 'srila-prabhupada.html']
for page in test_pages:
    url = f"http://localhost:{PORT}/{page}"
    try:
        with urllib.request.urlopen(url, timeout=5) as res:
            print(f"{page}: HTTP {res.status}, length: {len(res.read())}")
    except Exception as e:
        print(f"Error fetching {page}: {e}")

httpd.shutdown()
print("Test completed.")
