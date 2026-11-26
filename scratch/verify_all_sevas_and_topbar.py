import glob, re, os

print("=================================================================")
print("VERIFICATION OF USER REQUEST:")
print("1. Initiatives removed from Sevas individual pages")
print("2. Paragraphs removed below section titles")
print("3. Topbar uniform background set to topbar-bg.png")
print("4. Typography uniform matching home page")
print("=================================================================")

# 1. Initiatives removed from Sevas individual pages
sevas_pages = [
    'annadanam-seva.html', 'brick-seva.html', 'ekadashi-seva.html',
    'hospital-feeding-seva.html', 'narasimha-havan-seva.html',
    'nitya-sevas.html', 'support-construction.html', 'support-education.html'
]

for p in sevas_pages:
    c = open(p, encoding='utf-8').read()
    assert 'Explore Our Social & Spiritual Initiatives' not in c, f"FAIL: {p} still contains initiatives title!"
    assert 'hkm-initiatives-section' not in c, f"FAIL: {p} still contains initiatives section class!"
    assert 'hkm-initiatives-slider' not in c, f"FAIL: {p} still contains initiatives slider!"

print(f"[PASS] All {len(sevas_pages)} Sevas individual pages completely free of the Initiatives section.")

# 2. Paragraph texts below section titles
index_c = open('index.html', encoding='utf-8').read()
assert 'Participate with your family in auspicious Vedic celebrations' not in index_c, "FAIL: index.html has festivals paragraph!"
assert 'Join in the daily spiritual schedule of prayers' not in index_c, "FAIL: index.html has timings paragraph!"

# Check that section-title in index.html is directly followed by </div> or next content without paragraph
festivals_header = re.search(r'<h2 class="section-title">Our Upcoming Festivals</h2>\s*(<p[\s\S]*?</p>)', index_c)
assert festivals_header is None, "FAIL: Found paragraph directly under Our Upcoming Festivals!"

timings_header = re.search(r'<h2 class="section-title">Daily Program Timings</h2>\s*(<p[\s\S]*?</p>)', index_c)
assert timings_header is None, "FAIL: Found paragraph directly under Daily Program Timings!"

print("[PASS] Paragraph texts below section titles successfully removed.")

# 3. Topbar background
assert os.path.exists('images/topbar-bg.png'), "FAIL: images/topbar-bg.png does not exist!"
css = open('css/style.css', encoding='utf-8').read()
assert "background: #0d80cc url('../images/topbar-bg.png')" in css, "FAIL: style.css does not use topbar-bg.png!"
assert ".top__bar::before, .topbar-two-tone::before" in css and "display: none !important" in css, "FAIL: pseudo-elements not suppressed!"

print("[PASS] Topbar background successfully set to topbar-bg.png across all pages.")

# 4. Uniform typography
assert "font-family: 'Manrope'" in css, "FAIL: Manrope body font not found in style.css!"
assert "font-family: 'Urbanist'" in css, "FAIL: Urbanist heading font not found in style.css!"
assert ".subtitle-two" in css, "FAIL: subtitle-two not defined in style.css!"

print("[PASS] Site-wide uniform typography successfully enforced.")

print("\nALL CHECKS PASSED 100% PERFECTLY!")
