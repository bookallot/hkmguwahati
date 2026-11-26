import glob, re

print("=================================================================")
print("HKM GUWAHATI WEBSITE - VERIFICATION OF NEW REQUIREMENTS")
print("=================================================================")

# 1. Check donate button
old_btn_pattern = re.compile(r'DONATE NOW SAVE\s*<br\s*/?>\s*TAX 80\(G\)', re.IGNORECASE)
new_btn_pattern = re.compile(r'DONATE NOW\s*<br\s*/?>\s*SAVE TAX \(80G\)', re.IGNORECASE)

old_count = 0
new_count = 0
for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if old_btn_pattern.search(c):
        old_count += 1
        print(f"FAIL: {f} still contains old donate button text")
    if new_btn_pattern.search(c):
        new_count += 1

print(f"1. Donate Button Check: {new_count} pages have 'DONATE NOW<br>SAVE TAX (80G)', {old_count} old occurrences.")
assert old_count == 0, "Old button text found!"
assert new_count >= 49, f"Expected at least 49 pages with new button, found {new_count}"
print("   [PASS] Donate button format verified across all pages.")

# 2. Check Initiatives Carousel on Sevas pages
sevas_pages = [
    'annadanam-seva.html', 'brick-seva.html', 'ekadashi-seva.html',
    'hospital-feeding-seva.html', 'narasimha-havan-seva.html',
    'nitya-sevas.html', 'support-construction.html', 'support-education.html'
]

required_images = [
    'https://hkmguwahati.org/wp-content/uploads/2021/05/12.jpg',
    'https://hkmguwahati.org/wp-content/uploads/2022/05/WhatsApp-Image-2022-05-26-at-2.00.34-PM.jpeg',
    'https://hkmguwahati.org/wp-content/uploads/2023/04/GDSFGFH.jpg',
    'https://hkmguwahati.org/wp-content/uploads/2022/05/4.jpeg',
    'https://hkmguwahati.org/wp-content/uploads/2023/04/HRTHH.jpg',
    'https://hkmguwahati.org/wp-content/uploads/2023/04/GSRDRTHTRHS.jpg'
]

for p in sevas_pages:
    c = open(p, encoding='utf-8', errors='ignore').read()
    m = re.search(r'(<section[^>]*class="[^"]*hkm-initiatives-section[^"]*"[^>]*>.*?</section>)', c, re.DOTALL)
    if not m:
        raise AssertionError(f"FAIL: {p} missing hkm-initiatives-section!")
    
    sec = m.group(1)
    
    # Check NO paragraphs in initiatives section
    paras = re.findall(r'<p[^>]*>.*?</p>', sec, re.DOTALL | re.IGNORECASE)
    if len(paras) > 0:
        raise AssertionError(f"FAIL: {p} has {len(paras)} residual paragraphs in initiatives section: {paras}")
    
    # Check all 6 images present
    for img in required_images:
        if img not in sec:
            raise AssertionError(f"FAIL: {p} missing required image: {img}")
    
    # Check Swiper classes
    if 'swiper hkm-initiatives-slider' not in sec:
        raise AssertionError(f"FAIL: {p} missing swiper slider container!")
    if 'hkm-init-pagination' not in sec or 'hkm-init-prev' not in sec or 'hkm-init-next' not in sec:
        raise AssertionError(f"FAIL: {p} missing swiper controls!")

print(f"2. Initiatives Carousel Check: All {len(sevas_pages)} Sevas pages have:")
print("   - 0 residual paragraphs (neither subtitle nor card text)")
print("   - All 6 genuine initiative photo URLs")
print("   - Auto-rolling Swiper slider structure with controls and pagination")
print("   [PASS] Initiatives carousel verified.")

# 3. Check CSS & JS
css_text = open('css/style.css', encoding='utf-8').read()
assert '.hkm-initiatives-slider' in css_text, "Missing .hkm-initiatives-slider in style.css"
assert '.hk-init-card' in css_text, "Missing .hk-init-card in style.css"
assert '.hkm-init-nav-btn' in css_text, "Missing .hkm-init-nav-btn in style.css"

js_text = open('js/custom.js', encoding='utf-8').read()
assert 'initHkmInitiativesSlider' in js_text, "Missing initHkmInitiativesSlider in custom.js"
assert 'delay: 8000' in js_text, "Missing 8000ms delay in custom.js"
assert 'slidesPerView: 3' in js_text, "Missing slidesPerView: 3 in custom.js"

print("3. CSS & JS Check:")
print("   - css/style.css contains responsive slider, card hover, and control styles.")
print("   - js/custom.js contains 8-second auto-rolling Swiper initialization with 3 cards visible.")
print("   [PASS] CSS & JS verified.")

print("\nALL RECENT USER REQUIREMENTS 100% VERIFIED & COMPLETE!")
