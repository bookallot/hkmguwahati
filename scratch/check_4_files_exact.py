for f in ['ekadashi-seva.html', 'index.html', 'nitya-sevas.html', 'support-education.html']:
    with open(f, 'r', encoding='utf-8') as fp:
        t = fp.read()
    s = t.find('<div class="modal fade" id="liveDonationModal"')
    print(f"{f}: start at {s}")
    if s != -1:
        # find where it ends
        end = t.find('<!-- Razorpay Official Checkout SDK -->', s)
        print(f"  Razorpay SDK at {end}")
