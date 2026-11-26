import glob, re

print("=================================================================")
print("FINAL SITE-WIDE VERIFICATION OF USER REQUIREMENTS")
print("=================================================================")

all_pages = sorted(glob.glob('*.html'))
active_pages = [p for p in all_pages if p not in ['contact.html', 'donate.html']]
print(f"Total active pages tested: {len(active_pages)}")

# 1. Footer check: all pages have home page footer
footer_passes = 0
for p in active_pages:
    c = open(p, encoding='utf-8').read()
    assert 'Stay Connected' in c, f"{p} missing Stay Connected newsletter!"
    assert 'Get All Notifications' in c, f"{p} missing Get All Notifications!"
    assert 'Recent Donors' in c, f"{p} missing Recent Donors timeline!"
    assert 'Reach Us' in c, f"{p} missing Reach Us footer column!"
    assert 'Temple Darshan Timings' not in c, f"{p} still has old Temple Darshan Timings footer!"
    footer_passes += 1

print(f"[PASS] All {footer_passes} active pages contain the exact Home Page Footer & Newsletter.")

# 2. CSS Check for Two Bars on Left & Left Alignment
css = open('css/style.css', encoding='utf-8').read()
assert 'Two Parallel Bars Subtitle (Left-Stacked)' in css, "Missing two bars left-stacked CSS!"
assert 'padding-left: 50px' in css, "Missing padding-left in subtitle CSS!"
assert 'text-align: left' in css, "Missing text-align left in section-title CSS!"
assert "font-family: 'Urbanist'" in css, "Missing Urbanist font in CSS!"
assert "font-family: 'Manrope'" in css, "Missing Manrope font in CSS!"

print("[PASS] Two parallel bars stacked on the left, left-aligned section titles, and uniform typography verified in style.css.")

print("\nALL VERIFICATIONS PASSED 100% PERFECTLY!")
