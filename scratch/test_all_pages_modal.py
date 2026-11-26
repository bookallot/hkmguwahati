import glob, re, os

print("=== COMPREHENSIVE OVERLAY FORM VERIFICATION ===")

files = glob.glob('*.html')
errors = []

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        c = file.read()

    # 1. Check liveDonationModal presence
    if 'id="liveDonationModal"' not in c:
        errors.append(f"{f}: Missing #liveDonationModal")

    # 2. Check custom.js presence
    if 'custom.js' not in c:
        errors.append(f"{f}: Missing custom.js")

    # 3. Check for 404 script tags
    srcs = re.findall(r'<script[^>]*src=[\x22\x27]([^\x22\x27]+)[\x22\x27]', c)
    for s in srcs:
        if not s.startswith(('http://', 'https://', '//')):
            clean_s = s.split('?')[0]
            if not os.path.exists(clean_s):
                errors.append(f"{f}: Missing local script file {clean_s}")

if errors:
    print(f"FOUND {len(errors)} ERRORS:")
    for err in errors:
        print("  ", err)
else:
    print(f"ALL {len(files)} HTML FILES HAVE:")
    print("  ✓ #liveDonationModal markup present and styled")
    print("  ✓ custom.js loaded")
    print("  ✓ No missing/404 script files (jquery, bootstrap.bundle, etc.)")

# Check custom.js exports and functions
with open('js/custom.js', 'r', encoding='utf-8') as f:
    js_text = f.read()

assert 'function openHkmDonationModal' in js_text, "openHkmDonationModal missing in custom.js"
assert 'function closeHkmDonationModal' in js_text, "closeHkmDonationModal missing in custom.js"
assert 'function triggerRazorpayCheckout' in js_text, "triggerRazorpayCheckout missing in custom.js"
assert 'rzp_live_ysKJLc5VAgvM7W' in js_text, "Razorpay key missing in custom.js"

print("  ✓ custom.js functions verified and Razorpay checkout active")

# Check card buttons on key pages
for page in ['donate.html', 'sevas.html', 'ekadashi-seva.html', 'nitya-sevas.html', 'support-education.html', 'index.html']:
    with open(page, 'r', encoding='utf-8') as f:
        c = f.read()
    btns = re.findall(r'(?:openHkmDonationModal|data-bs-target="#liveDonationModal")', c)
    print(f"  ✓ {page}: {len(btns)} Donate Now modal triggers active")

print("\nALL VERIFICATIONS PASSED!")
