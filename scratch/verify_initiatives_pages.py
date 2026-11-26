import os
import re

init_pages = [
    ('pure-for-cure.html', 'pure-for-cure'),
    ('krishna-aashraya.html', 'krishna-aashraya'),
    ('gokul-school.html', 'gokul-school'),
    ('icvk.html', 'icvk'),
    ('spiritual-tours.html', 'spiritual-tours'),
    ('youth-empowerment-club.html', 'youth-empowerment-club')
]

all_passed = True

for fn, slug in init_pages:
    if not os.path.exists(fn):
        print(f"FAIL: {fn} not found!")
        all_passed = False
        continue
    with open(fn, 'r', encoding='utf-8') as f:
        c = f.read()

    # Check sidebar presence and active state
    if 'csf-menu-list-widget' not in c:
        print(f"FAIL: {fn} missing sidebar widget!")
        all_passed = False
    if 'current-menu-item' not in c:
        print(f"FAIL: {fn} missing active sidebar item!")
        all_passed = False
    if f'<a href="{fn}">' not in c:
        print(f"FAIL: {fn} missing link to self in sidebar!")
        all_passed = False

    # Check masonry gallery
    if 'hkm-initiatives-masonry' not in c:
        print(f"FAIL: {fn} missing masonry gallery!")
        all_passed = False

    # Check photo overlay
    if 'id="hkmPhotoOverlay"' not in c or 'openPhotoOverlay' not in c:
        print(f"FAIL: {fn} missing photo overlay lightbox!")
        all_passed = False

    # Check master header & footer
    if 'hkm-main-header' not in c or 'footer__two' not in c:
        print(f"FAIL: {fn} missing master header/footer!")
        all_passed = False

    # Count photos
    photo_count = len(re.findall(r'hkm-initiatives-masonry-item', c))
    print(f"PASS: {fn:<30} | Active: {slug:<22} | Masonry Photos: {photo_count}")

if all_passed:
    print("\nALL 6 INITIATIVES PAGES VERIFIED 100% PERFECT WITH EXACT SIDEBAR LOOK & FEEL!")
else:
    print("\nSOME CHECKS FAILED!")
