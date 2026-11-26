import glob

total = 0
has_modal = 0
has_rp = 0
missing_modal = []
missing_rp = []

for f in glob.glob('*.html'):
    total += 1
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'id="liveDonationModal"' in c:
        has_modal += 1
    else:
        missing_modal.append(f)
    if 'checkout.razorpay.com' in c:
        has_rp += 1
    else:
        missing_rp.append(f)

print(f"Total HTML: {total}, With Modal: {has_modal}, With Razorpay SDK: {has_rp}")
if missing_modal:
    print("Missing modal:", missing_modal)
if missing_rp:
    print("Missing RP:", missing_rp)
