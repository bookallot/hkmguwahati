import glob, os, re

errors = []

# 1. Check custom.js
with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()

if 'rzp_live_ysKJLc5VAgvM7W' not in cjs:
    errors.append("custom.js missing Razorpay API key")
if 'handleOverlayDonationSubmit' not in cjs:
    errors.append("custom.js missing handleOverlayDonationSubmit")
if 'handleInpageDonationSubmit' not in cjs:
    errors.append("custom.js missing handleInpageDonationSubmit")
if 'triggerRazorpayCheckout' not in cjs:
    errors.append("custom.js missing triggerRazorpayCheckout")
if 'openHkmDonationModal' not in cjs:
    errors.append("custom.js missing openHkmDonationModal")

# 2. Check HTML files
html_files = glob.glob('*.html')
modal_count = 0
rp_count = 0

for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        c = f.read()
    if 'id="liveDonationModal"' in c:
        modal_count += 1
        # verify fields in modal
        if 'hkmModalDonorName' not in c:
            errors.append(f"{hf} modal missing hkmModalDonorName")
        if 'hkmModalDonorEmail' not in c:
            errors.append(f"{hf} modal missing hkmModalDonorEmail")
        if 'hkmModalDonorContact' not in c:
            errors.append(f"{hf} modal missing hkmModalDonorContact")
        if 'hkmModalDonorAddress' not in c:
            errors.append(f"{hf} modal missing hkmModalDonorAddress")
        if 'hkmModalAmountSelect' not in c:
            errors.append(f"{hf} modal missing hkmModalAmountSelect")
        if 'hkmModalCustomAmount' not in c:
            errors.append(f"{hf} modal missing hkmModalCustomAmount")
        if 'Proceed to Payment' not in c:
            errors.append(f"{hf} modal missing Proceed to Payment button")
    if 'checkout.razorpay.com' in c:
        rp_count += 1
    if 'Only one donation form per page allowed' in c:
        errors.append(f"{hf} still has 'Only one donation form per page allowed'")
    if 'webxdp-form' in c:
        errors.append(f"{hf} still has 'webxdp-form'")

# 3. Check 5 Seva Pages in-page form
seva_5 = ['annadanam-seva.html', 'brick-seva.html', 'hospital-feeding-seva.html', 'narasimha-havan-seva.html', 'support-construction.html']
for sp in seva_5:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    if 'hkm-inpage-donation-box' not in c:
        errors.append(f"{sp} missing hkm-inpage-donation-box")
    if 'handleInpageDonationSubmit' not in c:
        errors.append(f"{sp} missing handleInpageDonationSubmit call")
    if 'Proceed to Payment' not in c:
        errors.append(f"{sp} missing Proceed to Payment CTA in in-page form")

# 4. Check Maps in index.html & contact-us.html
for mf in ['index.html', 'contact-us.html']:
    with open(mf, 'r', encoding='utf-8') as f:
        c = f.read()
    if 'GET DIRECTIONS' not in c:
        errors.append(f"{mf} missing GET DIRECTIONS button")
    if 'google.com/maps' not in c:
        errors.append(f"{mf} missing Google Map iframe")
    if 'Mandir Address' not in c:
        errors.append(f"{mf} missing Mandir Address")

print("=== VERIFICATION SUMMARY ===")
print(f"Total HTML files checked: {len(html_files)}")
print(f"Files with overlay donation modal: {modal_count}/{len(html_files)}")
print(f"Files with Razorpay SDK: {rp_count}/{len(html_files)}")
print(f"Total Errors: {len(errors)}")
if errors:
    for e in errors[:10]:
        print(" ERROR:", e)
else:
    print("ALL VERIFICATIONS PASSED PERFECTLY!")
