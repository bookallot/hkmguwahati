import os, re

errors = []

# 1. Check donate.html
if not os.path.exists('donate.html'):
    errors.append("donate.html does not exist")
else:
    with open('donate.html', 'r', encoding='utf-8') as f:
        d = f.read()
    
    # Check sections
    for sec in ['Nitya Seva', 'Special Seva', 'Charitable Seva', 'Direct Bank Transfer']:
        if sec not in d:
            errors.append(f"donate.html missing section: {sec}")
    
    # Check all 11 cards
    cards = [
        ('Mangal Aarti', '1,100'),
        ('Shringar Aarti', '2,100'),
        ('Bhog Aarti', '5,100'),
        ('Sandhya Aarti', '11,000'),
        ('Narasimha Havan Seva', '5,100'),
        ('Ekadashi Bhog Seva', '2,100'),
        ('Festival Seva', '5,100'),
        ('Annadanam Seva', '800'),
        ('Pure for Cure Hospital Annadanam', '800'),
        ('Gokul School (Support Education)', '11,000'),
        ('Brick Donation (Gokul School)', '11,000')
    ]
    for c_title, c_rate in cards:
        if c_title not in d:
            errors.append(f"donate.html missing card: {c_title}")
        if c_rate not in d:
            errors.append(f"donate.html missing rate {c_rate} for {c_title}")
    
    # Check bank details
    if '31490589334' not in d:
        errors.append("donate.html missing bank account 31490589334")
    if 'SBIN0009201' not in d:
        errors.append("donate.html missing bank IFSC SBIN0009201")
    
    # Check modal in donate.html
    if 'border-top: 6px solid #f5861f' not in d:
        errors.append("donate.html modal missing top saffron line")
    if 'Proceed to Payment' not in d:
        errors.append("donate.html missing Proceed to Payment CTA")
    if 'checkout.razorpay.com' not in d:
        errors.append("donate.html missing Razorpay SDK script")

# 2. Check custom.js
with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()

if 'rzp_live_ysKJLc5VAgvM7W' not in cjs:
    errors.append("custom.js missing Razorpay API key")
if 'copyText' not in cjs:
    errors.append("custom.js missing copyText helper")
if 'handleModalSevaChange' not in cjs:
    errors.append("custom.js missing handleModalSevaChange")
if 'HKM_SEVA_RATES' not in cjs:
    errors.append("custom.js missing HKM_SEVA_RATES table")

# 3. Check donate.html links across all HTML files
import glob
html_files = glob.glob('*.html')
missing_topbar_link = []
missing_header_btn_link = []

for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'href="donate.html"' not in c and hf != 'donate.html':
        missing_topbar_link.append(hf)
    if 'border-top: 6px solid #f5861f' not in c:
        errors.append(f"{hf} modal missing top saffron line")

print("=== VERIFICATION RESULTS ===")
print(f"Total HTML files: {len(html_files)}")
print(f"Files with donate.html link: {len(html_files) - len(missing_topbar_link)}/{len(html_files)}")
if missing_topbar_link:
    print("Files missing donate.html link:", missing_topbar_link)
print(f"Total Errors Found: {len(errors)}")
if errors:
    for e in errors:
        print("  ERROR:", e)
else:
    print("ALL TESTS & VERIFICATIONS PASSED PERFECTLY!")
