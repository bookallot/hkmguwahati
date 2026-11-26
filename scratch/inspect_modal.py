import re

with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Find liveDonationModal
modal_match = re.search(r'(<div[^>]*id=["\']liveDonationModal["\'].*?</div>\s*</div>\s*</div>\s*</div>)', idx, re.DOTALL)
if modal_match:
    print("Found liveDonationModal in index.html:")
    print(modal_match.group(1)[:1000])
else:
    # search where liveDonationModal is mentioned
    for line in idx.splitlines():
        if 'liveDonationModal' in line or 'razorpay' in line.lower():
            print("Line:", line[:120])

# Also check razorpay script in index.html
rp_match = re.search(r'(<script[^>]*checkout\.razorpay\.com.*?</script>)', idx, re.DOTALL)
if rp_match:
    print("Found Razorpay script tag:", rp_match.group(1))

# Check inline script for razorpay in index.html
for script in re.findall(r'<script>(.*?)</script>', idx, re.DOTALL):
    if 'razorpay' in script.lower():
        print("Found Razorpay inline script:\n", script[:800])
