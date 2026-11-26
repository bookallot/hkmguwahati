import os, re

seva_pages = [
    'annadanam-seva.html',
    'brick-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'support-construction.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'support-education.html'
]

print("=== VERIFYING SEVAS INDIVIDUAL PAGES CTA BUTTONS ===")

all_passed = True
for sp in seva_pages:
    with open(sp, 'r', encoding='utf-8') as f:
        c = f.read()
    
    # Check modal presence
    has_modal = 'id="liveDonationModal"' in c
    has_rp_sdk = 'checkout.razorpay.com' in c
    
    # Check CTA buttons on cards if present
    ek_btns = re.findall(r'<a[^>]*class="[^"]*elementskit-btn[^"]*"[^>]*>[\s\S]*?</a>', c)
    valid_ek_btns = [b for b in ek_btns if 'data-bs-target="#liveDonationModal"' in b and 'openHkmDonationModal' in b]
    
    # Check inpage form if present
    has_inpage = 'hkm-inpage-donation-box' in c
    
    # Check header donate btn
    has_header_donate_modal = 'class="hkm-donate-orange-btn" data-bs-toggle="modal"' in c
    
    print(f"\n{sp}:")
    print(f"  Overlay Modal: {'PASS' if has_modal else 'FAIL'}")
    print(f"  Razorpay SDK: {'PASS' if has_rp_sdk else 'FAIL'}")
    print(f"  Header CTA Modal Trigger: {'PASS' if has_header_donate_modal else 'FAIL'}")
    if ek_btns:
        print(f"  Card CTA Buttons: {len(valid_ek_btns)}/{len(ek_btns)} wired to Overlay Modal ({'PASS' if len(valid_ek_btns)==len(ek_btns) else 'FAIL'})")
    if has_inpage:
        print(f"  In-Page Donation Form with Proceed to Payment: PASS")
    
    if not has_modal or not has_rp_sdk or not has_header_donate_modal:
        all_passed = False
    if ek_btns and len(valid_ek_btns) != len(ek_btns):
        all_passed = False

if all_passed:
    print("\nALL 8 SEVAS INDIVIDUAL PAGES PASSED VERIFICATION WITH 100% SUCCESS!")
else:
    print("\nSOME CHECKS FAILED!")
