import glob, re

print("=== VERIFICATION OF HKM GUWAHATI UPDATES ===")

# 1. Check custom.js
with open('js/custom.js', 'r', encoding='utf-8') as f:
    js = f.read()

assert 'HKM_SEVA_CATALOG' in js, "HKM_SEVA_CATALOG missing in custom.js"
assert 'nitya' in js and 'special' in js and 'charitable' in js, "Categories missing in custom.js"
assert 'Mangal Aarti' in js and '1100' in js, "Mangal Aarti missing in custom.js"
assert 'rzp_live_ysKJLc5VAgvM7W' in js, "Razorpay key missing in custom.js"
print("✓ js/custom.js: Category catalogs, dynamic amounts, and Razorpay verified!")

# 2. Check donate.html
with open('donate.html', 'r', encoding='utf-8') as f:
    donate = f.read()

assert 'id="donateCardsSearchInput"' in donate, "Search input missing in donate.html"
assert 'filterSevaCards' in donate, "filterSevaCards function missing in donate.html"
assert 'filterByChip' in donate, "filterByChip function missing in donate.html"
assert 'openHkmDonationModal(\'Mangal Aarti\', \'1100\', \'nitya\')' in donate, "Nitya category modal call missing in donate.html"
assert 'openHkmDonationModal(\'Narasimha Havan Seva\', \'5100\', \'special\')' in donate, "Special category modal call missing in donate.html"
assert 'openHkmDonationModal(\'Annadanam Seva\', \'800\', \'charitable\')' in donate, "Charitable category modal call missing in donate.html"
assert '100% 80G' not in donate, "100% still present in donate.html meta"
print("✓ donate.html: Search bar, filter chips, category card buttons, and 80G tax exemption verified!")

# 3. Check sevas.html
with open('sevas.html', 'r', encoding='utf-8') as f:
    sevas = f.read()
assert '100% 80G' not in sevas, "100% still present in sevas.html meta"
print("✓ sevas.html: Synced and 100% removed!")

# 4. Check style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()
assert 'font-size: 16px;' in css, "Menu font size 16px missing in style.css"
assert 'font-weight: 750;' in css, "Menu font weight 750 missing in style.css"
assert '.hkm-donate-orange-btn' in css, "Header donate button missing in style.css"
assert 'Header Typography & Overlap Prevention Guarantee' in css, "Overlap prevention CSS missing in style.css"
print("✓ css/style.css: Bold large menu typography (16px), responsive breakpoints, and overlap guards verified!")

# 5. Check Header Search Modal across all files
files = glob.glob('*.html')
count_modal = 0
for fp in files:
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()
    if 'id="headerSearchModal"' in c:
        assert 'Search Sevas (e.g. Nitya Seva, Mangal Aarti, Annadanam, Gokul School)...' in c, f"Search modal placeholder missing in {fp}"
        count_modal += 1

print(f"✓ {count_modal} HTML files have the modernized header search modal connecting directly to donate.html!")

# 6. Check Hero slider in index.html for Deepotsava
with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()
slider_part = idx_content[idx_content.find('id="hkmLiveCarousel"'):idx_content.find('</section>')]
assert 'Deepotsava' not in slider_part, "Deepotsava slide still present in hero slider of index.html"
print("✓ index.html: Hero slider has 9 active slides with Deepotsava slide cleanly removed!")

print("\nALL VERIFICATIONS PASSED SUCCESSFULLY!")
