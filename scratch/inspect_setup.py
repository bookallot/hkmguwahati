import re
import os

with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

modals = re.findall(r'id=["\']([^"\']*modal[^"\']*)["\']', text, re.I)
print("Modals in MASTER_FOOTER:", set(modals))

scripts = re.findall(r'<script[^>]*src=["\']([^"\']+)["\']', text, re.I)
print("Scripts in MASTER_FOOTER:", scripts)

# Check index.html for donation modal or razorpay
if os.path.exists('index.html'):
    with open('index.html', 'r', encoding='utf-8') as f:
        idx = f.read()
    idx_modals = re.findall(r'id=["\']([^"\']*modal[^"\']*)["\']', idx, re.I)
    print("Modals in index.html:", set(idx_modals))
    print("Razorpay in index.html:", 'razorpay' in idx.lower())

# Check js/custom.js
if os.path.exists('js/custom.js'):
    with open('js/custom.js', 'r', encoding='utf-8') as f:
        cjs = f.read()
    print("Razorpay in js/custom.js:", 'razorpay' in cjs.lower())
    print("custom.js length:", len(cjs))
