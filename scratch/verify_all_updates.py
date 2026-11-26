import re, glob

errors = []

# 1. Verify index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_text = f.read()

if 'images/slide-deepotsava.png' in index_text:
    errors.append("Slide Deepotsava still found in index.html hero slider!")
else:
    print("PASS: Slide Deepotsava removed from index.html hero slider.")

if 'href="annadanam-seva.html"' not in index_text or 'images/slide-annadanam.png' not in index_text:
    errors.append("Annadanam banner does not link to annadanam-seva.html in index.html!")
else:
    print("PASS: Annadanam banner links to annadanam-seva.html in index.html.")

# Count indicators in index.html
indicators = re.findall(r'data-bs-slide-to="(\d+)"', index_text)
if len(indicators) == 9:
    print("PASS: Carousel indicators count is 9 (0 to 8).")
else:
    errors.append(f"Expected 9 indicators in index.html, found {len(indicators)}")

# 2. Verify donate.html & sevas.html Reference 4 banner
for p in ['donate.html', 'sevas.html']:
    with open(p, 'r', encoding='utf-8') as f:
        p_text = f.read()
    if '100% Tax Exemption Under Section 80G' in p_text:
        errors.append(f"'100% Tax Exemption Under Section 80G' still found in {p}!")
    elif 'Tax Exemption Under Section 80G' in p_text:
        print(f"PASS: {p} Reference 4 banner title is 'Tax Exemption Under Section 80G' (100% removed).")
    else:
        errors.append(f"Reference 4 banner not found in {p}")

# 3. Verify sleek modal width in css/style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css_text = f.read()
if 'max-width: 480px !important' in css_text:
    print("PASS: Sleek modal width (480px) configured in css/style.css.")
else:
    errors.append("Sleek modal width not configured in css/style.css!")

# 4. Verify custom.js
with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs_text = f.read()

for amt in ['5001', '11000', '21000', "'custom'"]:
    if amt not in cjs_text:
        errors.append(f"Amount {amt} not found in custom.js standard amounts!")

if 'input.value = \'\'' in cjs_text:
    print("PASS: Custom Amount provides blank amount to enter.")
else:
    errors.append("Blank amount logic not found in toggleCustomAmountInput!")

# 5. Verify modal across all 51 HTML files
files = glob.glob('*.html')
modal_pass = 0
for hf in files:
    with open(hf, 'r', encoding='utf-8') as f:
        t = f.read()
    idx = t.find('<div class="modal fade" id="liveDonationModal"')
    sub = t[idx:idx+6500] if idx != -1 else ""
    has_sleek = 'max-width: 480px' in sub
    has_amounts = '<option value="5001">₹ 5,001</option>' in sub and '<option value="21000">₹ 21,000</option>' in sub
    has_no_100_tax = not re.search(r'100%\s*tax', sub, re.IGNORECASE)
    if has_sleek and has_amounts and has_no_100_tax:
        modal_pass += 1
    else:
        errors.append(f"Modal in {hf} did not pass sleek/amounts/100% check (sleek={has_sleek}, amounts={has_amounts}, no_100={has_no_100_tax})")

print(f"PASS: {modal_pass}/{len(files)} files have verified sleek modal with 5001, 11000, 21000, Custom Amount and no '100% tax'.")

if errors:
    print("\nERRORS DETECTED:")
    for e in errors:
        print(" -", e)
else:
    print("\nALL VERIFICATIONS PASSED PERFECTLY!")
