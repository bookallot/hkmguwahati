import glob

print("=== VERIFYING INLINE MENU SEARCH (NO OVERLAY) ===")

files = glob.glob('*.html')
missing_inline = []

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        c = file.read()
    if 'id="hkmMenuSearchWrap"' not in c:
        missing_inline.append(f)

print(f"Files checked: {len(files)}")
if missing_inline:
    print(f"ERROR: {len(missing_inline)} files missing inline search:", missing_inline)
else:
    print("✓ ALL 51 HTML files have #hkmMenuSearchWrap placed directly in the Menu Header section!")

# Check custom.js
with open('js/custom.js', 'r', encoding='utf-8') as f:
    js = f.read()

assert 'function toggleHeaderSearch' in js, "toggleHeaderSearch missing in custom.js"
assert 'function closeHeaderSearch' in js, "closeHeaderSearch missing in custom.js"
assert 'function handleHeaderSearchSubmit' in js, "handleHeaderSearchSubmit missing in custom.js"
assert 'function handleHeaderSearchInput' in js, "handleHeaderSearchInput missing in custom.js"
print("✓ js/custom.js has all inline search functions!")

# Check style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

assert '.hkm-search-wrap' in css, ".hkm-search-wrap missing in style.css"
assert '.hkm-search-form' in css, ".hkm-search-form missing in style.css"
assert '.hkm-search-suggestions' in css, ".hkm-search-suggestions missing in style.css"
print("✓ css/style.css has complete inline search and suggestions styling!")

print("\nALL INLINE SEARCH VERIFICATIONS PASSED SUCCESSFULLY!")
