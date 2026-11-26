import glob, re

pages_with_inner_breadcrumbs = []
pages_with_multiple_navs = []

for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'id="breadcrumbs"' in c or 'elementor-widget-breadcrumbs' in c:
        pages_with_inner_breadcrumbs.append(f)
    
    # Check all <nav> tags
    navs = re.findall(r'<nav[^>]*>', c, re.IGNORECASE)
    if len(navs) > 1:
        pages_with_multiple_navs.append((f, len(navs), navs))

print(f"Pages with inner elementor breadcrumbs: {len(pages_with_inner_breadcrumbs)}")
for p in pages_with_inner_breadcrumbs:
    print(" -", p)

print(f"\nPages with multiple <nav> tags: {len(pages_with_multiple_navs)}")
for p, count, tags in pages_with_multiple_navs:
    print(f" - {p}: {count} nav tags -> {tags}")
